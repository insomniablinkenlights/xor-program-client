import ctypes
import os
import sys
import time

os.environ["SDL_RENDER_DRIVER"] = "opengl"

import sdl3

class UIElement:
    x = 0
    y = 0
    w = 0
    h = 0
    #name, drawfunc
    children = []
    def __init__(self, name, drawfunc):
        self.name = name
        self.drawfunc = drawfunc

def main() -> int:
    if not sdl3.SDL_Init(sdl3.SDL_INIT_VIDEO):
        sdl3.SDL_Log("Couldn't initialize SDL: %s".encode() % sdl3.SDL_GetError())
        return 1

    window = ctypes.POINTER(sdl3.SDL_Window)()
    renderer = ctypes.POINTER(sdl3.SDL_Renderer)()

    if not sdl3.SDL_CreateWindowAndRenderer(
        "Background color using PySDL3".encode(), 350, 350, 0, window, renderer
    ):
        sdl3.SDL_Log("Couldn't create window/renderer: %s".encode() % sdl3.SDL_GetError())
        sdl3.SDL_Quit()
        return 1

    sdl3.SDL_SetRenderVSync(renderer, 1)  # Turn on vertical sync
    sdl3.SDL_SetWindowResizable(window, True)

    event = sdl3.SDL_Event()
    running = True

    while running:
        while sdl3.SDL_PollEvent(ctypes.byref(event)):
            if event.type == sdl3.SDL_EVENT_QUIT:
                running = False
            
        
        r = 21
        g = 27
        b = 35
        sdl3.SDL_SetRenderDrawColor(renderer, r, g, b, sdl3.SDL_ALPHA_OPAQUE)
        sdl3.SDL_RenderClear(renderer)
        sdl3.SDL_RenderPresent(renderer)

    sdl3.SDL_DestroyRenderer(renderer)
    sdl3.SDL_DestroyWindow(window)
    sdl3.SDL_Quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())
