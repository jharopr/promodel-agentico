import ctypes
import json
import time
import warnings
from pathlib import Path

import win32con
import win32gui
import win32ui
import win32clipboard
import win32api
import win32process
from ctypes import wintypes
from PIL import Image
from pywinauto import Application
from pywinauto.findwindows import find_elements

warnings.filterwarnings('ignore', category=UserWarning)
import os
# Con varias ventanas de ProModel abiertas, elegir una por texto del título: PROMODEL_TITULO=archivo_de_la_nacion
_filtro=os.environ.get('PROMODEL_TITULO','')
_todas=find_elements(class_name='pmWClass',top_level_only=True)
matches=[e for e in _todas if _filtro.lower() in e.name.lower()]
if len(matches)!=1:
    raise RuntimeError(f'Se esperaba una ventana de ProModel (filtro {_filtro!r}); hay: {[e.name for e in _todas]}')
MAIN = matches[0].handle
app = Application(backend='win32').connect(handle=MAIN)
main = app.window(handle=MAIN)

def state():
    print('WINDOWS', [(w.handle, w.window_text(), w.is_enabled()) for w in app.windows() if w.is_visible()])
    print('CHILDREN', [(w.handle, w.class_name(), w.window_text()[:150], str(w.rectangle())) for w in main.descendants() if w.is_visible() and w.class_name() not in ('ToolbarWindow32','ReBarWindow32','msctls_statusbar32','Button')])

def capture(window=main, path=None):
    path = path or str(Path(__import__('tempfile').gettempdir()) / 'promodel_actual.png')
    hwnd = window.handle
    left, top, right, bottom = win32gui.GetWindowRect(hwnd)
    width, height = right-left, bottom-top
    hdc = win32gui.GetWindowDC(hwnd)
    src = win32ui.CreateDCFromHandle(hdc)
    dst = src.CreateCompatibleDC()
    bmp = win32ui.CreateBitmap()
    bmp.CreateCompatibleBitmap(src, width, height)
    dst.SelectObject(bmp)
    ctypes.windll.user32.PrintWindow(hwnd, dst.GetSafeHdc(), 2)
    image = Image.frombuffer('RGB', (width,height), bmp.GetBitmapBits(True), 'raw', 'BGRX', 0, 1)
    image.save(path)
    win32gui.DeleteObject(bmp.GetHandle())
    dst.DeleteDC()
    src.DeleteDC()
    win32gui.ReleaseDC(hwnd,hdc)

def command(number):
    win32gui.PostMessage(MAIN, win32con.WM_COMMAND, number, 0)
    time.sleep(.25)

def button(control):
    root=win32gui.GetAncestor(control.handle,2)
    if not win32gui.IsWindowEnabled(root):
        raise RuntimeError('A modal dialog blocks this button')
    win32gui.PostMessage(control.parent().handle, win32con.WM_COMMAND, control.control_id(), control.handle)
    time.sleep(.35)

class GUITHREADINFO(ctypes.Structure):
    _fields_=[('cbSize',wintypes.DWORD),('flags',wintypes.DWORD)]+[(n,wintypes.HWND) for n in ('active','focus','capture','menuOwner','moveSize','caret')]+[('caretRect',wintypes.RECT)]

def keyboard_focus(control):
    root=win32gui.GetAncestor(control.handle,2)
    app.window(handle=root).set_focus()
    target_thread=win32process.GetWindowThreadProcessId(MAIN)[0]
    this_thread=win32api.GetCurrentThreadId()
    ctypes.windll.user32.AttachThreadInput(this_thread,target_thread,True)
    try:
        win32gui.SetFocus(control.handle)
    finally:
        ctypes.windll.user32.AttachThreadInput(this_thread,target_thread,False)
    time.sleep(.1)
    info=GUITHREADINFO()
    info.cbSize=ctypes.sizeof(info)
    ctypes.windll.user32.GetGUIThreadInfo(target_thread,ctypes.byref(info))
    if info.focus!=control.handle:
        raise RuntimeError(f'Unexpected keyboard focus {info.focus}, expected {control.handle}')

def edits(table):
    return sorted([e for e in table.descendants(class_name='Edit') if e.parent().class_name()=='OwnerEdit'], key=lambda e:e.rectangle().left)

def setcell(table, index, value):
    es=edits(table)
    es[index].click_input()
    keyboard_focus(es[index])
    escaped=''.join('{'+c+'}' if c in '+^%~(){}' else c for c in str(value))
    es[index].type_keys('^a'+escaped+'{TAB}', with_spaces=True, set_foreground=False)
    time.sleep(.12)

def save_dialog(title, path):
    d=app.window(title=title)
    d.wait('exists enabled',timeout=5)
    es=[e for e in d.descendants(class_name='Edit') if e.is_visible()]
    print('SAVE_EDITS',[(e.handle,e.window_text()) for e in es])
    es[0].set_edit_text(str(Path(path).resolve()))
    b=d.child_window(control_id=1,class_name='Button')
    button(b)
    time.sleep(.4)
    if d.exists() and d.is_visible():
        win32gui.PostMessage(d.handle,win32con.WM_COMMAND,1,b.handle)
        time.sleep(.4)

def paste_editor(editor,text):
    editor.click_input(coords=(70,25))
    keyboard_focus(editor)
    win32clipboard.OpenClipboard()
    try:
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(text.replace('\r\n','\n').replace('\n','\r\n'))
    finally:
        win32clipboard.CloseClipboard()
    editor.type_keys('^a^v',set_foreground=False)
    time.sleep(.2)
    editor.type_keys('^a^c',set_foreground=False)
    time.sleep(.1)
    win32clipboard.OpenClipboard()
    try:
        actual=win32clipboard.GetClipboardData(win32con.CF_UNICODETEXT)
    finally:
        win32clipboard.CloseClipboard()
    if actual.replace('\r\n','\n').rstrip()!=text.replace('\r\n','\n').rstrip():
        raise RuntimeError('Logic text differs from source after paste')

def logic(text):
    frame=main.child_window(class_name='MleFrame')
    frame.wait('exists visible',timeout=5)
    editor=frame.child_window(class_name_re='BCGPEditCtrl.*')
    paste_editor(editor,text)
    win32gui.PostMessage(frame.handle,win32con.WM_CLOSE,0,0)
    time.sleep(.35)

def modal_logic(title_pattern,text):
    d=app.window(title_re=title_pattern)
    d.wait('exists visible',timeout=5)
    editor=d.child_window(class_name_re='BCGPEditCtrl.*')
    paste_editor(editor,text)
    win32gui.PostMessage(d.handle,win32con.WM_COMMAND,500,0)
    d.wait_not('visible',timeout=3)

if __name__=='__main__':
    state()
    capture()
