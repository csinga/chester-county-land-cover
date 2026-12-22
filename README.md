# Land cover in Chester County

Pennsylvania, USA · County mapping

A detailed land cover legend makes it possible to examine the mix of agriculture, woodland and development across Chester County.

I mapped the county at several levels of development intensity and kept the reference layers separate. In the companion workflow, independent reference samples test whether the mapped classes are accurate. Weighting by mapped area avoids giving a rare class the same influence as a widespread one.

[![Chester County classification and reference layers](https://csinga.github.io/previews/chester.jpg)](https://csinga.github.io/media/chester.png)

[Portfolio study](https://csinga.github.io/projects/chester/) · [Plate 1](https://csinga.github.io/media/chester.png)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

A simple count gives 16 correct observations out of 20. Weighting by mapped area changes the estimate from 80% to 86%.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python accuracy.py
python accuracy.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](accuracy.py) · [Tests](test_accuracy.py)

## How it works

Use mapped hectares for each stratum and reference counts grouped first by mapped class, then by independently observed class. Multiply each row proportion by the mapped area weight. The diagonal gives adjusted overall accuracy, row precision gives user accuracy, and column recall gives producer accuracy.

## Interpretation and limits

This estimator assumes simple random sampling within each mapped class. Clustered or unequal-probability designs need their own estimators and uncertainty analysis. Keep reference observations independent of classifier training.

Author · Cedric Singa
