"""Static Flet/Pyodide browser export with a real HTML image and native share."""
import base64


def open_browser_export(data, filename, share_first=False):
    try:
        from js import document, window, navigator, File, Uint8Array
        from pyodide.ffi import create_proxy, to_js
    except ImportError:
        return False

    # A real DOM button preserves the user activation required by Web Share.
    overlay = document.createElement('div')
    overlay.style.cssText = ('position:fixed;inset:0;z-index:2147483647;background:#141620;'
                             'color:white;overflow:auto;padding:16px;font:16px sans-serif;')
    overlay.setAttribute('role', 'dialog')
    overlay.setAttribute('aria-label', 'Calendar image export')
    heading = document.createElement('h2')
    heading.textContent = 'Share image' if share_first else 'Preview & Save Image'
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
    # Construct the file before the click, not after an asynchronous export.
    array = Uint8Array.new(to_js(data))
    file = File.new(to_js([array]), filename, to_js({'type': 'image/png'}, dict_converter=window.Object.fromEntries))
    payload = to_js({'files': [file]}, dict_converter=window.Object.fromEntries)

    def share(event):
        try:
            if not navigator.canShare(payload):
                status.textContent = 'Image sharing is unavailable. Try saving the image or opening in an external browser.'
                return
            promise = navigator.share(payload)
            import asyncio

            async def observe():
                try:
                    await promise
                except Exception:
                    status.textContent = 'Sharing cancelled or unavailable. You can still save the image.'

            asyncio.ensure_future(observe())
        except Exception:
            status.textContent = 'Image sharing is unavailable. Try saving the image instead.'

    try:
        supported = bool(navigator.canShare(payload))
    except Exception:
        supported = False
    if supported:
        button('Share Image', share)
    else:
        status.textContent += ' Native image sharing is not supported by this browser.'
    overlay.appendChild(image)
    document.body.appendChild(overlay)
    return True
