"""Static Flet/Pyodide browser export with a real HTML image."""
import base64


def open_browser_export(data, filename):
    try:
        from js import document
        from pyodide.ffi import create_proxy
    except ImportError:
        return False

    overlay = document.createElement('div')
    overlay.style.cssText = ('position:fixed;inset:0;z-index:2147483647;background:#141620;'
                             'color:white;overflow:auto;padding:16px;font:16px sans-serif;')
    overlay.setAttribute('role', 'dialog')
    overlay.setAttribute('aria-label', 'Calendar image export')
    heading = document.createElement('h2')
    heading.textContent = 'Preview & Save Image'
    overlay.appendChild(heading)
    status = document.createElement('p')
    status.textContent = 'Long-press the image to save it, or open this page in Chrome or Safari if saving is blocked.'
    overlay.appendChild(status)
    uri = 'data:image/png;base64,' + base64.b64encode(data).decode('ascii')
    image = document.createElement('img')
    image.src = uri
    image.alt = filename
    image.style.cssText = 'display:block;max-width:100%;height:auto;margin:16px auto;'
    callbacks = []

    def button(label, handler):
        control = document.createElement('button')
        control.textContent = label
        control.style.cssText = 'padding:12px;margin:4px;cursor:pointer;font:inherit;'
        proxy = create_proxy(handler)
        callbacks.append((control, proxy))
        control.addEventListener('click', proxy)
        overlay.appendChild(control)
        return control

    def close(event):
        overlay.remove()
        for control, proxy in callbacks:
            control.removeEventListener('click', proxy)
            proxy.destroy()
        callbacks.clear()

    button('Close', close)
    link = document.createElement('a')
    link.href = uri
    link.download = filename
    link.textContent = 'Save PNG'
    link.style.cssText = 'display:inline-block;padding:12px;color:#85DFFF;'
    overlay.appendChild(link)
    overlay.appendChild(image)
    document.body.appendChild(overlay)
    return True
