# AI for Beginners - പഠിച്ച പാഠങ്ങൾ

Microsoft AI for Beginners-ലെ Neural Networks ഭാഗം, ഓരോ ആശയവും ഒരു ചെറിയ Python file ആയി.
ഓരോ file-ലും ലളിതമായ വിശദീകരണവും ഒരു real-world ഉദാഹരണവും ഉണ്ട്. Run ചെയ്താൽ ഫലം കാണാം.

| # | വിഷയം | Real-world ഉദാഹരണം | ഫയൽ |
|---|---|---|---|
| 1 | Perceptron-ന്റെ ആശയം (weights, threshold) | കുട എടുക്കണോ | [01_umbrella_perceptron.py](01_umbrella_perceptron.py) |
| 2 | Perceptron തെറ്റിൽ നിന്ന് പഠിക്കുന്നു, epochs | WillHire interview | [02_willhire_perceptron.py](02_willhire_perceptron.py) |
| 3 | ഒരു Perceptron-ന് XOR പഠിക്കാൻ പറ്റില്ല | കോണിപ്പടിയിലെ two-way switch | [03_xor_perceptron_fails.py](03_xor_perceptron_fails.py) |
| 4 | OR, AND, NAND gates, XOR multi-layer network | ബാങ്ക് locker, ക്ലാസ്സിലെ ശിക്ഷ | [04_logic_gates_xor_network.py](04_logic_gates_xor_network.py) |
| 5 | Trained model = weights + architecture, ONNX | അമ്മയുടെ സാമ്പാർ recipe | [05_save_load_model.py](05_save_load_model.py) |
| 6 | ഏറ്റവും ചെറിയ Backpropagation (2 → 12) | Hotel-ലെ ഉപ്പ് പരാതി | [06_backprop_simple.py](06_backprop_simple.py) |
| 7 | XOR network സ്വയം പഠിക്കുന്നു (numpy) | - | [07_backprop_xor_numpy.py](07_backprop_xor_numpy.py) |
| 8 | Learning rate, Gradient Descent | ഇരുട്ടത്ത് താഴ്വരയിലേക്ക് ഇറങ്ങൽ | [08_learning_rate.py](08_learning_rate.py) |
| 9 | Learning rate decay | Car park ചെയ്യൽ | [09_learning_rate_decay.py](09_learning_rate_decay.py) |
| 10 | Activation function: ReLU | ഓഫീസിലെ sales bonus | [10_relu_activation.py](10_relu_activation.py) |

## Run ചെയ്യാൻ

```
cd "ai for beginners"
python 01_umbrella_perceptron.py
```

പാഠം 7-ന് മാത്രം numpy വേണം: `pip install numpy`. Google Colab-ലും ഓരോ file-ഉം നേരിട്ട് paste ചെയ്ത് run ചെയ്യാം.

പാഠം 5 run ചെയ്യുമ്പോൾ `model.json` എന്ന file ഉണ്ടാകും. അതാണ് "trained model".
