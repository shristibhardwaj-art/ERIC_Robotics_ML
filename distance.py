class DistanceEstimator:
    def __init__(self, focal_length=800):
        self.focal_length = focal_length
        self.object_heights = {
            "traffic cone": 0.70,
            "road barrier": 0.90,
            "stop sign": 0.75
        }

    def estimate(self, class_name, box_height):
        real_height = self.object_heights.get(class_name.lower())

        if real_height is None or box_height <= 0:
            return None

        distance = (real_height * self.focal_length) / box_height
        return round(distance, 2)
