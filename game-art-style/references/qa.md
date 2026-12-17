# QA / Python usage
Run from skill root with Python 3 and Pillow (`python -m pip install Pillow`). Never claim execution without results. All dimensions native pixels; alpha bbox is exclusive right/bottom. Transparent sprites must have actual transparent pixels; tile opaque; FX exception; shadow only black alpha77. For tight fully opaque rectangular assets classify explicitly as tile/opaque as appropriate. Preserve originals. For threshold correction record threshold, crop, proportional nearest resize, offset and manual edge review; never stretch to pass. Compare 1x/2x/4x and approved material crops. Head landmarks must be manually identified and recorded in native coords; ratio standing height/(chin y - crown y), exclude hanging hair; no guessed landmark pass. Width is flexible reference, height exact. Inspect projection against approved geometry. Pixel statistics are diagnostic, not proof of art; material-level color count needs segmentation and review. Tile boundary jump is diagnostic, not an exact edge-equality requirement; visually inspect all compatible phase pairs and mixed 16x16; check wall trim heights and door clearance manually. Engine collision and interaction require actual engine tests.

Commands (replace paths with actual asset paths):
```
python scripts/validate_dimensions.py asset.png 128 96 --tolerance 2
python scripts/validate_alpha.py asset.png --kind body
python scripts/analyze_pixel_style.py asset.png
python scripts/validate_tiles.py tile.png repeat.png --kind floor
python scripts/build_atlas.py manifest.json atlas.png
python scripts/assemble_scene.py layout.json room.png
python scripts/run_calibration.py
python scripts/self_test.py
```
For height-only dimensions use width 0. For tile variants use --other second.png, test all allowed pairs. Atlas manifest is list of {id,path,approval,pivot,offset}; only APPROVED by default; --allow-candidates is diagnostic only. Layout is {canvas:[w,h],objects:[{path,xy:[x,y],layer,sort_y,scale:1}]}; xy is top-left, convert from logical pivot using offset before call. Integer coordinates only. Do not claim layout function verifies collisions. Production data must supply actual pivot/offset; calibration atlas has null metadata where unknown. 6px spacing and exact RGBA roundtrip. For production preserve source canvas metadata when trimming. Review each check separately; N/A only when truly not applicable. Overall approval needs necessary checks and human sign-off. Raw and corrected reports in assets/calibration/report.json; candidates are not production assets. Test room is back-wall-only technical harness, not final cutaway or lighting design.
