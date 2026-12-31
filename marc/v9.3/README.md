# Marc V9.3 • office build kit

[Download the complete ZIP](https://github.com/raphaelcharriez/marc/raw/main/office/archive/Marc-V93.zip) · [Open the bench guide](https://raphaelcharriez.github.io/marc/marc/v9.3/START.html) · [Printable PDF](Manual.pdf) · [Shopping list](Shopping.csv)

Extract everything, open START.html in a browser and start with job 01. The PDF is the print companion. Checkboxes use local browser storage when available. Save progress exports a private text file. Keep measurements and exports outside the public repo. The included Blender file is the unchanged V9.2 geometry. Frames 1, 61 and 121 show assembly, modules and phone service. The HTML and CSV part IDs correspond to the 3MF object names. No physical markings are added.

Use only this job queue for the V9.3 trial. Older folders are references. Jobs.csv lists plates in sequence, Parts.csv gives nominal print bounds, Hardware.csv gives installed counts and Fit.csv is a blank worksheet. Each 3MF is an unsliced geometry file. Choose the actual office printer, build surface and material. Confirm print orientation and support removal in preview. Packaging checks do not establish printer compatibility. The current design is a supported dry fit, with dummy power components, one trial P14-10 coupling, the S22 gauge and no live electronics.

Prices are historical line totals from the project. Recheck listings and kit contents before paying. The hold section is incomplete for powered operation. No budget approval for an energized robot.

For maintainers, generate the exploded cutaways with render.py in Blender with V9.2 open. Dogs.png is the V8.9 detail. Run python3 guide.py, node print.cjs with local Chrome and the project Playwright dependency, then python3 pack.py from this directory. Run the repo handoff check as well.
