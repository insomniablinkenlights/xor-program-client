class UIElement:
        x = 0
        y = 0
        w = 0
        h = 0
        visible = True
        scrolly = 0
        maxscrolly = 0
        #name, drawfunc
        children = [] #first child is at the starting point of the scroll
        #data
        def __init__(self, name, drawfunc):
            self.name = name
            self.drawfunc = drawfunc

def UIElement_ChatMessage(this, renderer):
    #this.data.text (emojis replaced with ##), this.data.emojis -> {imagedata, offsetchars}
    sdl3.SDL_SetRenderDrawColor(renderer, 100, 255, 100, sdl3.SDL_ALPHA_OPAQUE)
    rect = sdl3.SDL_FRect()
    rect.x = this.x
    rect.y = this.y
    rect.w = this.w
    rect.h = this.h
    sdl3.SDL_RenderFillRect(renderer, rect)
def UIElement_ChatImage(this, renderer):
    return
def god(this):
    elements = this.members
    containerw = this.w
    containerh = this.h
    ox = this.x
    oy = this.y
    if(this.name == "MessagesList"):
        oy -= this.scrolly
    totaly = 0
    for i in elements:
        match i.name:
            case "ChatMessage":
                #we have a minimum x, y (prioritise lower y) and then we attach emoji and so on
                totalh = 0
                totalw = 0
                totalyy = 0
                if(i.data.text.len()*FontSizeX < containerw):
                    totalw = i.data.text.len()*FontSizeX
                    totalh = FontSizeY
                    totalyy = totalh
                else:
                    totalw = containerw
                    totalh = FontSizeY*ceil(i.data.text.len()*FontSizeX/containerW)
                    totalyy = totalh
                for j in i.children:
                    if(j.name == "ChatImage"):
                        ppx = min(max(600, containerw/2), containerw)
                        j.w = ppx
                        j.h = ppx*(j.data.image.height/j.data.image.width)
                        totalw = max(ppx, totalw)
                        totalh = totalh + j.h
                yafterstack = (oy+containerh)-totalh-totaly
                totaly += totalh
                i.h = totalh
                i.w = totalw
                i.x = ox
                i.y = yafterstack
                for j in i.children:
                    if(j.name == "ChatImage"):
                        j.x = ox
                        j.y = yafterstack+totalyy
                        totalyy += j.h
                if(i.y+i.h<oy):
                    i.visible = False
                break
def RenderElementAndChildren(this, renderer):
    this.drawfunc(this, renderer)
    for i in this.children:
        RenderElementAndChildren(i, renderer)
