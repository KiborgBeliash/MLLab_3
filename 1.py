!pip -q install pgmpy

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import itertools
import kagglehub

try:
    from pgmpy.models import DiscreteBayesianNetwork as BayesianNetwork
except ImportError:
    from pgmpy.models import BayesianModel as BayesianNetwork

from pgmpy.inference import VariableElimination

path = kagglehub.dataset_download("yasserh/titanic-dataset")
print("Путь к датасету:", path)