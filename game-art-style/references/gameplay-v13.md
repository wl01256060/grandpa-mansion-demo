# Gameplay calibration v1.3.0

- Use 1920×1080 16:9 presentation, 1.3× default camera, adjustable 1–2×. Keep native sprites unchanged by camera. Noninteger scaling needs visual review.
- Adult 150px, 64×64 grid, 224px wall. Bedroom 11×7, living room separate; choose its dimensions for actual navigation.
- 705 native px/s movement, subdivide collision checks, 90-second test. Preserve v16 interactions.
- Revised visible furniture sizes in scale.json; prior values in scale-v12-history.json. Footprint widths track revised visible width provisionally; actual colliders must be independently validated.
- Existing resized v15 sprites are calibration candidates, not approved production art. New art must follow native geometry without stretching. Separate grandpa, pillow, blanket, bed and front rail.
- Deliver playable demo, separate native PNG scenes, grid views, source manifest and actual QA. Never label a concept render as assembled or approved.
