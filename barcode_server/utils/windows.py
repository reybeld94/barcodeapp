import time

def activar_ventana(ventana):
    """
    Restaura y activa una ventana usando pygetwindow.
    """
    try:
        if ventana.isMinimized:
            ventana.restore()
        time.sleep(0.5)
        ventana.activate()
        time.sleep(0.5)
    except Exception as e:
        print(f"⚠️ Error activando ventana: {e}")
