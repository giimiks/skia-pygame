import math
import pygame
import numpy as np
import skia

import component_mngr 
#import component_f0ctory

WIDTH, HEIGHT = 1100, 960
CX = WIDTH//2
CY = HEIGHT//2

z_registry = component_mngr.ComponentRegistry()

# init pygame
pygame.display.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT), 0, 32)
screen.unlock()

# pixel buffer RGBA
pixels = np.zeros((HEIGHT, WIDTH, 4), dtype=np.uint8, order="C")

info = skia.ImageInfo.Make(
    WIDTH, HEIGHT,
    skia.ColorType.kRGBA_8888_ColorType,
    skia.AlphaType.kPremul_AlphaType
)
row_bytes = WIDTH * 4

# kresleni

class Test(component_mngr.Component):
    def __init__(self, pos_x, pos_y, width, height, z_order, z_registry):
        super().__init__(pos_x, pos_y, width, height, z_order, z_registry=z_registry)
    
    def draw(self, point_dict: dict[component_mngr.Component, tuple[int, int]] | None = None) -> pygame.Surface:
        CX, CY = self.CX, self.CY
        canvas = self.canvas
        R = 80
        N = 8
        canvas.clear(skia.Color(255, 255, 255, 255))
        paintFill = skia.Paint(
            Color=skia.Color(255, 255, 0, 255),
            StrokeWidth=5,
            Style=skia.Paint.kStroke_Style.kFill_Style,
            AntiAlias=True,
        )
        canvas.drawCircle(CX, CY, R, paintFill)

        paintOuter = skia.Paint(
            Color = skia.Color(255,200,0,255),
            StrokeWidth=5,
            Style=skia.Paint.kStroke_Style,
            AntiAlias=True
        )
        canvas.drawCircle(CX, CY, R, paintOuter)
        
        canvas.drawCircle(CX, CY, 2*R, paintOuter)
        paintText = skia.Paint(
                    Color=skia.Color(0, 0, 0, 255),
                    StrokeWidth=5,
                    Style=skia.Paint.kStroke_Style.kFill_Style,
                    AntiAlias=True,
                )
        for i in range(N):
            a = (i*2*math.pi)/N
            x1 = int(R*math.cos(a))
            y1 = int(R*math.sin(a))
            x2 = int(2*R*math.cos(a))
            y2 = int(2*R*math.sin(a))
            canvas.drawLine(CX+x1,CY+y1,CX+x2,CY+y2, paintOuter)
            canvas.drawCircle(CX+x2*1.4, CY+y2*1.4, R//4,paintOuter)
            if i==5:
                canvas.drawCircle(CX, CY, 2.5*R, paintOuter)
                canvas.drawString("Right Mindfulness", CX+x2*2.7,CY+y2-60, skia.Font(skia.Typeface("Arial"), R//3), paintText)
            if i==2:
                canvas.drawString("Right Livelihood", CX+x2-60,CY+y2*1.7, skia.Font(skia.Typeface("Arial"), R//3), paintText)
        return component_mngr.get_pg_surface(self.width, self.height, self.pixels, "RGBA")


test = Test(0,0,WIDTH, HEIGHT, 10, z_registry)

pygame_surface = test.draw()
# vykresleni na obrazovku
for x in z_registry.list:
    screen.blit(x[2].draw(), x[2].rect)
    pygame.display.flip()



# hlavni smycka
clock = pygame.time.Clock()
while pygame.QUIT not in [e.type for e in pygame.event.get()]:
    clock.tick(500)
