# Arrera Neuron Network — Interface Qt (`ann-qt`)

![Bannière Arrera Neuron Network](asset/baniere.png)

Fenêtres Qt de l'assistant **Arrera Neuron Network** (`ann-core`), faites avec PySide6 et
[Arrera Qt](https://github.com/Arrera-Librairy/Arrera_qt_python). Python 3.14.

Le dépôt contient :

- **`ann_qt/`** : le module, à installer dans chaque assistant ;
- **`src/` et `main.py`** : Opale, l'assistant qui sert à tester le module.

## Installer le module dans un assistant

```bash
python -m pip install "ann-qt @ git+https://github.com/ANN-Framework/Arrera-Neuron-Network-QT.git"
```

Le module ne contient **aucune image** : chaque assistant fournit les siennes, de deux façons.

| Images | Où les mettre |
|---|---|
| Placées dans les `.ui` | `asset/assistant.qrc`, voir ci-dessous |
| Choisies par le code (icône des fenêtres, `light/`, `dark/`, météo) | le dossier donné à `confQt(asset=...)` |

### 1. Créer `asset/assistant.qrc`

Copiez [`asset/assistant.qrc`](asset/assistant.qrc) et les images qu'il cite dans le dossier `asset` de
l'assistant, puis remplacez les images par les vôtres.

**Gardez tous les noms.** Si votre image s'appelle autrement, utilisez `alias` :

```xml
<file alias="light/task.png">images/ma_tache.png</file>
```

S'il manque un nom, il n'y a pas d'erreur, mais l'image reste vide.

### 2. Générer le module Python

Depuis la racine de l'assistant, à refaire **après chaque changement d'image** :

```bash
pyside6-rcc asset/assistant.qrc -o assistant_rc.py
```

`assistant_rc.py` doit porter ce nom et rester à la racine, à côté de `main.py`. Commitez-le avec le projet.

### 3. L'importer dans `main.py`

```python
import assistant_rc  # noqa: F401  (images des fenêtres d'ann_qt)
```

Sans ce fichier, les fenêtres ne s'ouvrent pas : `No module named 'assistant_rc'`.

### 4. Brancher les fenêtres sur `ann-core`

Après la création de la `QApplication` et du cerveau (`ABrain`) :

```python
from ann_qt import QtGuiManager, confQt

gest = brain.getGestionnaire()
gest.set_gui_manager(QtGuiManager(gest, confQt(asset="asset")))
```

[`src/GUIOpale.py`](src/GUIOpale.py) montre un exemple complet.

## Modifier les fenêtres du module

```bash
arrera-qt-designer ann_qt/ui/tache.ui
```

- Dans **`ann_qt/ui`**, utilisez seulement `asset/assistant.qrc` : ses adresses commencent par `:/assistant/`.
- Dans **`src/ui`** (Opale), utilisez `asset/opale.qrc` : ses adresses commencent par `:/opale/`.
- Pour un **nouveau `.ui`**, ajoutez le `.qrc` dans Designer : Explorateur de ressources, puis le crayon.
- Une **nouvelle image** dans `assistant.qrc` doit aussi être ajoutée dans celui de chaque assistant.

Après un changement d'image ou de `.qrc` :

```bash
pyside6-rcc asset/opale.qrc -o opale_rc.py
pyside6-rcc asset/assistant.qrc -o assistant_rc.py
```

## Lancer Opale

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

`.venv/bin/python test-gui.py` ouvre les fenêtres une par une, sans l'assistant.
