"""Master Manim CE entry point combining the Opening Frame and Scenes 1-6."""

from scene_1_hook import run_scene_1
from scene_2_concept import run_scene_2
from scene_3_intuition import run_scene_3
from scene_4_examples import run_scene_4
from scene_5_interpretation import run_scene_5
from scene_6_summary import run_scene_6
from scene_opening import run_opening
from styles import BaseMatrixScene


class MatricesFullVideo(BaseMatrixScene):
    """Complete 6-scene educational animation on Matrices and Matrix Operations."""

    def construct(self):
        run_opening(self)
        run_scene_1(self)
        run_scene_2(self)
        run_scene_3(self)
        run_scene_4(self)
        run_scene_5(self)
        run_scene_6(self)
