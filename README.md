# Bidalot RS en 3D

Reconstitution d'une moto Bidalot RS dans Autodesk Fusion, construite entièrement par des scripts Python à partir de photos.

![Vue du côté droit](Bidalot_RS_droite.png)

> **Projet de passionné, non officiel.** Il n'a aucun lien avec Bidalot ni avec les autres marques visibles sur le modèle. Les noms appartiennent à leurs propriétaires.

> **Cotes estimées.** Aucune cote officielle n'a été trouvée : les dimensions viennent de photos, avec une roue supposée de 55 cm. N'utilisez pas ce modèle pour fabriquer une pièce sans mesurer la vraie.

## Le modèle

- 29 composants, 315 corps, 17 liaisons, à l'échelle 1
- Moteur articulé sur biellettes : il recule quand la courroie monte dans le variateur
- Variateur, lanceur, allumage à rotor, pot sur rotule, freins à étriers 2 pistons

![Vue du côté gauche](Bidalot_RS_gauche.png)

![Détail du moteur et du variateur](Bidalot_RS_moteur.png)

## Voir la moto

Dans Fusion, ouvrez le fichier `Bidalot_RS.f3d`. Les scripts ne sont pas nécessaires.

## La reconstruire avec les scripts

Testé dans Fusion en français, sous Windows, en décembre 2026. Les apparences sont cherchées par leur nom français : dans une autre langue, il faut adapter la liste `MAT` de `lib.py`.

Dans Fusion, créez un script Python, collez-y ce code et indiquez le chemin du dossier `scripts`. Il travaille dans un nouveau document et prend environ 30 secondes.

```python
import adsk.core, adsk.fusion, sys

DOSSIER = r'C:\chemin\vers\bidalot-rs\scripts'

def run(context):
    app = adsk.core.Application.get()
    app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
    design = adsk.fusion.Design.cast(app.activeProduct)
    design.designIntent = adsk.fusion.DesignIntentTypes.HybridDesignIntentType
    design.designType = adsk.fusion.DesignTypes.DirectDesignType
    # les scripts refusent de travailler dans un document sans cette marque
    app.activeDocument.attributes.add('claude', 'bidalot', '1')

    if DOSSIER not in sys.path:
        sys.path.insert(0, DOSSIER)
    import runner
    runner.go(['lib.py', 'h_cine.py', 'a_chassis.py', 'g_frein.py', 'b_roulant.py'])
    runner.go(['lib.py', 'h_cine.py', 'c_moteur.py'])
    runner.go(['lib.py', 'd_carro.py'], 'coque(); carenage(); gardeboue(); reposepieds()')
    runner.go(['lib.py', 'h_cine.py', 'h_pose.py', 'h_joints.py', 'h_butee.py'], 'liaisons(); butees()')
```

L'ordre compte. Pour refaire le moteur, relancez aussi le châssis et la partie roulante avant, sinon des pièces sont en double.

## Les scripts

| Fichier | Rôle |
|---|---|
| `runner.py` | lance les autres scripts et tient un journal |
| `lib.py` | outils communs : formes, couleurs, échelle |
| `a_chassis.py` | cadre et bras oscillant |
| `g_frein.py` | étriers de frein |
| `b_roulant.py` | roues, fourche, commandes, amortisseurs |
| `c_moteur.py` | moteur, variateur, transmission, échappement |
| `d_carro.py` | coque, carénage, garde-boue, repose-pieds |
| `h_cine.py`, `h_pose.py` | calcul du mouvement du variateur et du moteur |
| `h_joints.py`, `h_butee.py` | liaisons |
| `h_film.py`, `h_sans.py`, `e_anim.py` | images de l'animation (`e_anim.py` : première version) |
| `corr.py`, `enc.py` | retouche des images et création de la vidéo, à lancer dans Blender |
| `verif.py`, `verif2.py` | recherche des pièces qui se chevauchent |

Les images et le journal vont dans un dossier `bidalot_rs` du dossier temporaire de Windows.

## Vous connaissez cette moto ?

Des cotes réelles ou des photos de détail aideraient beaucoup à corriger le modèle.

Modèle et scripts réalisés avec l'aide de Claude (Anthropic).

## Licence

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.fr) : vous pouvez réutiliser et modifier ce projet en citant DV3000-code, mais pas en faire un usage commercial. Texte complet dans [LICENSE](LICENSE). Cette licence ne donne aucun droit sur les noms et marques visibles sur le modèle.
