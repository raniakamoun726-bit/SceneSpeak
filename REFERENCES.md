# SceneSpeak — External References

This document records external resources used during the development of SceneSpeak.

Resources may include:

- Official programming documentation.
- Tutorials.
- Datasets.
- Research papers.
- Existing projects.
- External code examples.
- Third-party libraries.

## Reference Log

| Resource | URL | Used By | Purpose | Modifications |
|---|---|---|---|---|
| Open Images V7 dataset (Google) | https://storage.googleapis.com/openimages/web/index.html | Diyor | Source of the sample photos and object boxes for the first class list. Images are listed as CC BY 2.0, annotations as CC BY 4.0. | Only a small sample is used (about 100 photos per class). Boxes are cut out into one picture per object. |
| FiftyOne dataset zoo, Open Images V7 page | https://docs.voxel51.com/dataset_zoo/datasets/open_images_v7.html | Diyor | Downloading a small part of Open Images by class name (`ml/download_sample.py`). | The documented `load_zoo_dataset` call is put in a loop over our own class list with a fixed seed. |
| Open Images box annotation files | https://storage.googleapis.com/openimages/v6/oidv6-train-annotations-bbox.csv | Diyor | Counting how many usable boxes each candidate class has before choosing the classes. | None. The file is only read and counted. |

## Requirements

All borrowed or adapted code must include the relevant source URL in the source code comments.

Only resources actually used by the team should be recorded.
