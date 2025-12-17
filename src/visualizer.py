import cv2
import numpy as np
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class DetectionVisualizer:
    def __init__(self):
        self.overlay_alpha = 0.4
        self.original_alpha = 0.6

    def draw_results(self, image_path, all_polygons, best_poly, center_px,
                     buffer_radius_px, buffer_sqft, output_path):
        img = cv2.imread(str(image_path))
        if img is None:
            logger.error(f"Cannot load image: {image_path}")
            return

        overlay = img.copy()

        self._draw_buffer_zone(overlay, center_px, buffer_radius_px)

        self._draw_all_panels(overlay, all_polygons)

        if best_poly is not None:
            self._draw_selected_panel(overlay, best_poly)

        result = cv2.addWeighted(
            overlay, self.overlay_alpha, img, self.original_alpha, 0)

        self._add_annotations(result, buffer_sqft, best_poly is not None)

        cv2.imwrite(str(output_path), result)
        logger.info(f"Saved visualization: {output_path}")

    def _draw_buffer_zone(self, img, center, radius):
        cv2.circle(img, (int(center[0]), int(center[1])),
                   int(radius), (255, 255, 0), 2)

    def _draw_all_panels(self, img, polygons):
        for poly, _ in polygons:
            coords = np.array(poly.exterior.coords, dtype=np.int32)
            cv2.polylines(img, [coords], True, (0, 255, 255), 1)

    def _draw_selected_panel(self, img, poly):
        coords = np.array(poly.exterior.coords, dtype=np.int32)
        cv2.fillPoly(img, [coords], (0, 255, 0))
        cv2.polylines(img, [coords], True, (0, 255, 0), 3)

        centroid = poly.centroid
        cv2.putText(img, "TARGET PANEL",
                    (int(centroid.x) - 50, int(centroid.y)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)

    def _add_annotations(self, img, buffer_sqft, has_solar):
        cv2.putText(img, f"Buffer: {buffer_sqft} sq.ft",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        status_text = "SOLAR CONFIRMED" if has_solar else "NO SOLAR FOUND"
        color = (0, 255, 0) if has_solar else (0, 0, 255)
        cv2.putText(img, status_text, (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
