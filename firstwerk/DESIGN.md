# Design

## Idee

Die Startseite ist ein Haus. Man scrollt in der Richtung, in der das Wasser läuft: First, Schiefer, Kupfer, Traufe, Holzfassade, Pflaster. Ein Tropfen legt diesen Weg mit zurück. Auf den Bildern steht nichts, was es am Dach nicht gäbe.

## Farbe

Kupfer kommt nur als Material vor (Bilder, Patina-Abschnitt). Die Farbe für Handlungen ist Patina.

| Name | Wert | Verwendung |
|---|---|---|
| Nebel | `#dbe4e6` | Grundfläche |
| Dunst | `#eaf0f0` | zweite helle Fläche, Formular |
| Schiefer | `#1b252b` | dunkle Flächen |
| Tinte | `#131c20` | Text, Knöpfe auf Hell |
| Patina | `#a3d2c0` | Knöpfe auf Dunkel, ganze Abschnitte |
| Patina tief | `#17544a` | Auswahl, Fokus |

## Schrift

- Special Gothic Expanded One: Name und Überschriften. Breit wie ein First, nie kursiv, nie in Kapitälchen.
- Special Gothic: alles andere. 17 px Grundgröße, 600 für Links und Knöpfe.

## Zeichen

Zwei Bleche im Querschnitt, die sich zum Winkelstehfalz greifen. Zusammen lesen sie sich als F.

## Bild

- Eigene 3D-Modelle, warme Sonne von links, kühler Himmel. Keine Stockfotos und keine erfundenen Mitarbeiter.
- Unter Textfeldern ist die Textur im Export weicher gerechnet, statt einen Verlauf darüberzulegen.

## Bewegung

- Alles läuft von oben nach unten: Tropfen, Materialwechsel, Projektbilder.
- Bedienung reagiert in 160 bis 320 ms, erklärende Bewegung darf 900 ms dauern.
- Bei reduzierter Bewegung steht das Dach offen, der Tropfen ist angekommen, das Material blendet über.

## Vermeiden

Kacheln mit Symbolen, kleine Überzeilen, Nummern als Schmuck, Glas, Leuchten, Trennlinien.
