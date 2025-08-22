import pygetwindow as gw

def activar_ventana(win):
    """
    Activa (trae al frente) una ventana específica
    """
    try:
        if win.isMinimized:
            win.restore()
        win.activate()
        win.maximize()
    except Exception as e:
        print(f"❌ No se pudo activar la ventana: {e}")
