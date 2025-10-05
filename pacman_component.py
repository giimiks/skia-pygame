import math
import skia
import pygame
from component_mngr import Component, ComponentRegistry


class PacmanComponent(Component):
    def __init__(self, pos_x, pos_y, width, height, z_order, z_registry: ComponentRegistry):
        super().__init__(pos_x, pos_y, width, height, z_order, z_registry)
        self.R = min(width, height) * 0.35  # not the full height, otherwise geometry flies off-screen

    @Component.skia_flush_after
    def draw(self, _=None):
        canvas = self.canvas

        bg = skia.Paint(Color=skia.ColorWHITE)
        canvas.drawPaint(bg)

        canvas.save()
        canvas.translate(self.CX, self.R)

        R = self.R
        ecx, ecy = 0, -R * 0.5
        ro = R * 0.25
        ri = ro * 0.5

        eye_path = skia.Path()
        eye_path.moveTo(ecx + ro, ecy)
        eye_path.lineTo(ecx,      ecy + ro)
        eye_path.lineTo(ecx - ro, ecy)
        eye_path.lineTo(ecx,      ecy - ro)
        eye_path.close()

        eye_path.moveTo(ecx + ri, ecy)
        eye_path.lineTo(ecx,      ecy - ri)
        eye_path.lineTo(ecx - ri, ecy)
        eye_path.lineTo(ecx,      ecy + ri)
        eye_path.close()

        head_path = skia.Path()
        head_path.addCircle(0, 0, R)

        pacman = skia.Op(head_path, eye_path, skia.kDifference_PathOp)

        radial_shader = skia.GradientShader.MakeRadial(
            skia.Point(0, 0),
            R,
            [skia.ColorRED, skia.ColorYELLOW],
            [0.0, 1.0],                 
            skia.TileMode.kClamp       
)

        linear_shader = skia.GradientShader.MakeLinear(
            [skia.Point(0, 0), skia.Point(R,0)],
            [skia.ColorBLACK, skia.ColorWHITE],
            [0.0, 1.0],                 
            skia.TileMode.kClamp   
        )
        paint = skia.Paint(
            Shader=linear_shader,
            Style=skia.Paint.kFill_Style,
            
        )



        angle = math.radians(30)
        pusa_path = skia.Path()
        pusa_path.moveTo(0, 0)
        pusa_path.lineTo(1.4*R*math.cos(angle), 1.4*R*math.sin(angle))
        pusa_path.lineTo(1.4*R*math.cos(-angle), 1.4*R*math.sin(-angle))
        pusa_path.close()

        pacman = skia.Op(pacman, pusa_path, skia.kDifference_PathOp)

        canvas.drawPath(pacman, paint)

        canvas.clipPath(pacman, skia.ClipOp.kIntersect, True)
        self._draw_polka(canvas, R)
        canvas.restore()

        return self.pg_surface
    
    def _draw_polka(self, canvas: skia.Canvas, R: float):
        delta = R * 0.2  
        fr = R * 0.05  

        paint = skia.Paint(
            Color=skia.ColorGREEN,
            Style=skia.Paint.kFill_Style,
            AntiAlias=True
        )

        y = -R
        while y < R:
            x = -R
            while x < R:
                canvas.drawCircle(x, y, fr, paint)
                x += delta
            y += delta

    def resize(self, new_w: int, new_h: int):
        super().resize(new_w, new_h)
        self.R = min(self.width, self.height) * 0.35