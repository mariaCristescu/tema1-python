Python 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import pandas as pd
i
mport matplotlib.pyplot as plt
SyntaxError: invalid syntax
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    df = pd.read_csv("data.csv")
  File "C:\Users\Maria\AppData\Local\Programs\Python\Python310\lib\site-packages\pandas\io\parsers\readers.py", line 1026, in read_csv
    return _read(filepath_or_buffer, kwds)
  File "C:\Users\Maria\AppData\Local\Programs\Python\Python310\lib\site-packages\pandas\io\parsers\readers.py", line 620, in _read
    parser = TextFileReader(filepath_or_buffer, **kwds)
  File "C:\Users\Maria\AppData\Local\Programs\Python\Python310\lib\site-packages\pandas\io\parsers\readers.py", line 1620, in __init__
    self._engine = self._make_engine(f, self.engine)
  File "C:\Users\Maria\AppData\Local\Programs\Python\Python310\lib\site-packages\pandas\io\parsers\readers.py", line 1880, in _make_engine
    self.handles = get_handle(
  File "C:\Users\Maria\AppData\Local\Programs\Python\Python310\lib\site-packages\pandas\io\common.py", line 873, in get_handle
    handle = open(
FileNotFoundError: [Errno 2] No such file or directory: 'data.csv'
df= pd.read_csv(r"C:\Users\Maria\OneDrive\Desktop\tema1_Cristescu_Maria_Iulia\data.csv")
X = 11
Y = 9
plt.figure(figsize=(10, 5))
<Figure size 1000x500 with 0 Axes>
plt.plot(df["Durata"], label="Durata")
[<matplotlib.lines.Line2D object at 0x0000022739AB7B50>]
plt.plot(df["Puls"], label="Puls")
[<matplotlib.lines.Line2D object at 0x0000022739B443D0>]
plt.plt(df[MaxPuls"], label="MaxPuls")
           
SyntaxError: unterminated string literal (detected at line 1)
plt.plot(df["MaxPuls"], label="MaxPuls")
           
[<matplotlib.lines.Line2D object at 0x0000022739B44820>]
plt.plot(df["Calorii"], label="Calorii")
           
[<matplotlib.lines.Line2D object at 0x0000022739B44C70>]
plt.title("Toate valoriile (Durata, Puls, MaxPuls, Calorii)")
           
Text(0.5, 1.0, 'Toate valoriile (Durata, Puls, MaxPuls, Calorii)')
plt.xlabel("Index")
           
Text(0.5, 0, 'Index')
plt.ylabel("Valori")
           
Text(0, 0.5, 'Valori')
plt.legend()
           
<matplotlib.legend.Legend object at 0x0000022739B44A60>
plt.grid(True)
           
plt.show()
           
primele_x = df.head(X)
           
plt.figure(figsize=(10,5))
           
<Figure size 1000x500 with 0 Axes>
plt.plot(primele_x.index, primele_x["Durata"], label="Durata")
           
[<matplotlib.lines.Line2D object at 0x000002273AC0ED70>]
plt.plot(primele_x.index, primele_x["Puls"], label="Puls")
           
[<matplotlib.lines.Line2D object at 0x000002273AC0F190>]
plt.plot(primele_x.indexm primele_x["Calorii"], label="Calorii")
           
SyntaxError: invalid syntax. Perhaps you forgot a comma?
plt.plot(primele_x.index, primele_x["Calorii"], label="Calorii")
           
[<matplotlib.lines.Line2D object at 0x000002273AC0F5B0>]
plt.title(f"Primele {X} valori (Durata, Puls, Calorii)")
           
Text(0.5, 1.0, 'Primele 11 valori (Durata, Puls, Calorii)')
plt.xlabel("Index")
           
Text(0.5, 0, 'Index')
plt.ylabel("Valori")
           
Text(0, 0.5, 'Valori')
plt.legend()
           
<matplotlib.legend.Legend object at 0x000002273AC0F790>
>>> plt.grid(true)
...            
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    plt.grid(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> plt.grid(True)
...            
>>> plt.show()
...            
>>> ultimele_y = df.tail(Y)
...            
>>> plt.figure(figsize=(10,5))
...            
<Figure size 1000x500 with 0 Axes>
>>> plt.plot(ultimele_y.index, ultimele_y["Durata"], color="green", marker="D", label="Durata")
...            
[<matplotlib.lines.Line2D object at 0x0000022740976AD0>]
>>> plt.plot(ultimele_y.index, ultimele_y["Puls"], color="blue", marker="D", label="Puls")
...            
[<matplotlib.lines.Line2D object at 0x0000022740976EF0>]
>>> plt.title(f"Ultimele {Y} valori (Durata si Puls) - X%6 = 5")
...            
Text(0.5, 1.0, 'Ultimele 9 valori (Durata si Puls) - X%6 = 5')
>>> plt.xlabel("Index")
...            
Text(0.5, 0, 'Index')
>>> plt.ylabel("Valori")
...            
Text(0, 0.5, 'Valori')
>>> plt.legend()
...            
<matplotlib.legend.Legend object at 0x00000227409770A0>
>>> plt.grid(True)
...            
>>> plt.show()
...            
