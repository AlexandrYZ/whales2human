"""Independent synthetic controls for conventions and bounds."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
import measure


class Geometry(unittest.TestCase):
    def test_earlier_mic_points_toward_source(self):
        # Cartesian arms exactly 5 samples long. Pulse is earlier at +x by 5 ticks.
        metadata=dict(corner="3",samples_per_s=16000,x_cm="46.875",y_cm="46.875",up_cm="46.875")
        M=measure.design(metadata)
        for axis,channel in enumerate([1,3,0]):
            for sign in [-1,1]:
                pulse=np.zeros((96,4))
                for i in range(4):
                    pulse[40-5*sign*(channel==i),i]=.5
                ray=measure.ray(pulse,pulse,M,0)
                np.testing.assert_allclose(ray,sign*np.eye(3)[axis],atol=1.e-9)


if __name__=="__main__":
    unittest.main()
