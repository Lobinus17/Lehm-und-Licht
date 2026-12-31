# Lehm und Licht

Aufbauspiel im Browser: Du führst eine Inselstadt von der Steinzeit bis zur Moderne, mit Warenketten, Stadtteilen, Eisenbahn, Schiffen, Kolonien, Flüssen, Jahreszeiten, Wetter und Festen.

**Spielen:** https://lobinus17.github.io/Lehm-und-Licht/

## Auf dem iPad installieren

1. Den Link in Safari öffnen und warten, bis die Grafik geladen ist.
2. Auf „Teilen“ tippen, dann „Zum Home-Bildschirm“.
3. Das Spiel über das neue Symbol starten. Es läuft danach auch ohne Internet.

Spielstände liegen nur auf dem jeweiligen Gerät. Über Menü, „Code kopieren“ kommt eine Stadt auf ein anderes Gerät.

Wird das Spiel auf einem älteren iPad beendet oder ruckelt, hilft Menü, „Grafik: sparsam“.

## Aufbau

| Datei | Inhalt |
|---|---|
| `index.html`, `spiel.js` | Oberfläche, Darstellung (WebGL 2), Eingabe |
| `logik.js` | Spielregeln, Kartenerzeugung, Speichern und Laden |
| `auftrag.js` | Aufträge, Geschichten und Ansehen |
| `klang.js` | Musik und Geräusche |
| `bilder.js`, `bild/`, `tex/` | gerenderte Gebäude, Figuren und Bodentexturen |
| `app.js`, `sw.js`, `manifest.webmanifest`, `symbol/` | Web-App: Offline-Speicher, Updates, Symbol |
| `werkstatt/` | Quellen: Blender-Skripte und das Bauskript der Web-App |

`sw.js` enthält eine Versionsnummer aus dem Inhalt aller Dateien. Ändert sich eine Datei, muss das Bauskript neu laufen, sonst bekommen installierte Apps die Änderung nicht.

## Schriften

Alegreya Sans und Marcellus stehen unter der SIL Open Font License, siehe `schrift/`.
