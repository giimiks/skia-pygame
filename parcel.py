from cmath import e
import math
import skia
import pygame
import numpy as np
from component_mngr import Component, ComponentRegistry, get_pg_surface, scale_to_screen


class ParcelComponent(Component):
    def __init__(self, pos_x: int, pos_y: int,
                 width: int, height: int,
                 z_order: int,
                 z_registry: ComponentRegistry
        ):
        super().__init__(pos_x, pos_y, width, height, z_order, z_registry)
        self.obj_x = [33.261905, 73.327375, 37.79762, -70.303568, -15.119048, -55.18452]
        self.obj_y = [67.27976, 3.023812, 75.595238, 39.30952, 46.113096, 1.5119]

        self.x_min = min(self.obj_x)
        self.x_max = max(self.obj_x)
        self.y_min = min(self.obj_y)
        self.y_max = max(self.obj_y)

        self.world_width = self.x_max - self.x_min
        self.world_height = self.y_max - self.y_min

    @Component.skia_flush_after
    def draw(self, point_dict=None) -> pygame.Surface:
        canvas = self.canvas

        paint = skia.Paint(Color=skia.ColorWHITE)
        canvas.drawPaint(paint)

        # kolik pixelu se mi vejde na jednu jednotku realneho sveta
        scale_x = self.width / self.world_width
        scale_y = self.height / self.world_height

        scale = min(scale_x, scale_y)
        def scaleX(x):
            return scale_to_screen(x, self.x_min, scale)
        
        def scaleY(y):
            return scale_to_screen(y, self.y_min, scale)

        path = skia.Path()
        if self.obj_x and self.obj_y:
            path.moveTo(scaleX(self.obj_x[0]), scaleY(self.obj_y[0]))
            for x, y in zip(self.obj_x[1:], self.obj_y[1:]):
                path.lineTo(scaleX(x), scaleY(y))
            path.close()

        fill_paint = skia.Paint(
            Color=skia.ColorMAGENTA,
            Style=skia.Paint.kFill_Style
        )
        canvas.drawPath(path, fill_paint)

        if len(self.obj_x) >= 2 and len(self.obj_y) >= 2:
            A = (scaleX(self.obj_x[0]), scaleY(self.obj_y[0]))
            B = (scaleX(self.obj_x[1]), scaleY(self.obj_y[1]))
            self._draw_arrow(A, B, 40, canvas)
 
        return self.pg_surface

    def _draw_arrow(self, A: tuple[float, float], B: tuple[float, float],
                    tip_length: float, canvas: skia.Canvas):
        ax, ay = A
        bx, by = B
        ux = bx - ax
        uy = by - ay
        length = math.hypot(ux, uy)
        if length == 0:
            return
        ux /= length
        uy /= length

        v = np.array(B) - np.array(A)
        v = v/np.linalg.norm(v)
        
        C = np.array(B) - v*tip_length

        d = tip_length*0.25
        w = np.array([-ux, uy])

        F = C+w*d
        E = C-w*d
        


                # Draw main line
        pen = skia.Paint(
            Color=skia.ColorBLACK,
            StrokeWidth=4,
            Style=skia.Paint.kStroke_Style,
            StrokeJoin=skia.Paint.kMiter_Join,
            StrokeCap=skia.Paint.kRound_Cap
        )

        canvas.drawLine(ax, ay, bx, by, pen)

        tip_pen = skia.Paint(
            Color=skia.ColorBLUE,
            StrokeWidth=4,
            Style=skia.Paint.kStroke_Style,
            StrokeJoin=skia.Paint.kMiter_Join,
            StrokeCap=skia.Paint.kRound_Cap
        )
        path = skia.Path()

        path.moveTo(*F)
        path.lineTo(*B)
        path.lineTo(*E)
        canvas.drawPath(path, tip_pen)
        