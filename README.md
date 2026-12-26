# Zentraler Claude-Plugin-Marketplace

Dieses Repository bündelt Claude-Plugins in einem Marketplace namens `central-plugins`. Es enthält nur den Katalog
([`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json)). Die Plugins selbst werden bei der Installation
direkt aus ihren GitHub-Originalquellen geladen, es gibt hier keine Kopien. Jede Quelle ist auf einen festen Commit (`sha`)
fixiert: Neue Versionen der Autoren kommen erst an, wenn der Commit hier bewusst geändert wird.

| Plugin | Quelle | Inhalt | Lizenz |
|---|---|---|---|
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Ordner `plugin` | 1 Skill, 5 Agents, 3 Hooks | Apache-2.0 |
| `emil` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 23 Skills | MIT |
| `taste-skill` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 2 Skills, davon einer mit Stop-Hook | MIT |

## Kontoweit in Claude Code Cloud einrichten

Der Katalog muss dafür auf dem Standard-Branch `main` liegen.

1. [claude.ai/customize/plugins](https://claude.ai/customize/plugins) öffnen.
2. **Add → Add marketplace** wählen und `stemckealicia-design/claude-marketplace-neu-` eingeben (mit Bindestrich am Ende).
3. `impeccable`, `emil` und `taste-skill` jeweils einzeln mit **Add** hinzufügen. Der Marketplace allein installiert nichts.
4. Optional für den Marketplace **Sync automatically** einschalten. Das überträgt nur Änderungen an diesem Katalog,
   die fixierten Commits bleiben maßgeblich.
5. Eine **neue** Cloud-Session starten, mit beliebigem Repository. Laufende Sessions übernehmen neue Plugins nicht.

Zur Kontrolle in der neuen Session `/impeccable:impeccable`, `/emil:animate` oder `/taste-skill:taste-skill` aufrufen.

**Was nicht kontoweit wirkt:**

- `/plugin install` auf dem eigenen Rechner: Diese Installation gilt nicht in Cloud-Sessions.
- `extraKnownMarketplaces` in der `.claude/settings.json` eines Projekts: Cloud-Sessions fügen solche Marketplaces nicht hinzu.

### Lokal in der CLI

```bash
claude plugin marketplace add stemckealicia-design/claude-marketplace-neu-
claude plugin install impeccable@central-plugins
claude plugin install emil@central-plugins
claude plugin install taste-skill@central-plugins
```

## Weitere Plugins hinzufügen

1. **Commit bestimmen.** Der Befehl zeigt den aktuellen Commit der Quelle:

   ```bash
   git ls-remote https://github.com/owner/repo.git HEAD
   ```

2. **Inhalt prüfen.** Plugins können Befehle ausführen. Vor allem Hooks (`hooks/`, `hooks:` am Anfang einer `SKILL.md`),
   Skripte und MCP-Server (`.mcp.json`) in genau diesem Commit ansehen:
   `https://github.com/owner/repo/tree/<commit>`

3. **Eintragen.** In [`marketplace.json`](.claude-plugin/marketplace.json) einen Eintrag an `plugins` anhängen, mit dem
   vollständigen 40-stelligen Commit:

   ```json
   {
     "name": "plugin-name",
     "source": {
       "source": "github",
       "repo": "owner/repo",
       "sha": "<40-stelliger Commit>"
     },
     "description": "Kurzbeschreibung",
     "category": "design"
   }
   ```

   | Fall | `source` |
   |---|---|
   | Plugin liegt im Wurzelverzeichnis des Repositorys | `{ "source": "github", "repo": "owner/repo", "sha": "…" }` |
   | Plugin liegt in einem Unterordner | `{ "source": "git-subdir", "url": "https://github.com/owner/repo.git", "path": "ordner", "sha": "…" }` |
   | Eigenes Plugin in diesem Repository | `"./plugins/plugin-name"` (kein `sha` nötig) |

   - `name` sollte dem Namen in der `plugin.json` der Quelle entsprechen.
   - `version` nicht eintragen, wenn die Quelle sie schon in ihrer `plugin.json` setzt.
   - Hat die Quelle keine `plugin.json`, dient der Eintrag selbst als Manifest. Liegen die Skills nicht unter `skills/`,
     den Ort über das Feld `skills` angeben, zum Beispiel `"skills": ["./pfad"]`.

4. **Testen**, siehe [Änderungen testen](#änderungen-testen).
5. **Veröffentlichen.** Die Änderung nach `main` bringen, auf claude.ai beim Marketplace **Check for updates** wählen,
   das neue Plugin mit **Add** hinzufügen und eine neue Session starten.

## Bestehende Plugins aktualisieren

1. **Neuen Commit bestimmen:**

   ```bash
   git ls-remote https://github.com/pbakaus/impeccable.git HEAD
   git ls-remote https://github.com/emilkowalski/skills.git HEAD
   git ls-remote https://github.com/Leonxlnx/taste-skill.git HEAD
   ```

   Weicht der Commit vom `sha` in `marketplace.json` ab, gibt es Änderungen.

2. **Änderungen prüfen**, besonders an Hooks und Skripten:
   `https://github.com/owner/repo/compare/<alter-commit>...<neuer-commit>`

3. **`sha` ersetzen** und [testen](#änderungen-testen).
4. **Veröffentlichen.** Nach `main` bringen, auf claude.ai **Check for updates** wählen und eine neue Session starten.
   In der lokalen CLI:

   ```bash
   claude plugin marketplace update central-plugins
   claude plugin update plugin-name@central-plugins
   ```

   Claude Code erkennt Updates an der Versionsnummer in der `plugin.json` der Quelle. Hat der Autor sie nicht erhöht (bei
   `emil` üblich), das Plugin lokal stattdessen neu installieren:

   ```bash
   claude plugin uninstall emil@central-plugins
   claude plugin install emil@central-plugins
   ```

**Zurück zur alten Version:** den vorherigen `sha` wieder eintragen und genauso veröffentlichen.

Alternativ kann Claude das übernehmen, zum Beispiel in einer Session mit diesem Repository: „Prüfe, ob es für die Plugins
neue Commits gibt, fasse die Änderungen an Hooks und Skripten zusammen und aktualisiere nach meiner Freigabe den `sha`.“

### Änderungen testen

`validate` erkennt falsche Repositorys, Pfade oder Commits nicht, erst die Installation tut das. `CLAUDE_CONFIG_DIR` hält den
Test von der eigenen Konfiguration getrennt.

```bash
claude plugin validate . --strict
export CLAUDE_CONFIG_DIR="$(mktemp -d)"
claude plugin marketplace add ./
claude plugin install plugin-name@central-plugins
claude plugin details plugin-name
unset CLAUDE_CONFIG_DIR
```

### Plugins umbenennen oder entfernen

Umbenannte oder entfernte Plugins gehören in ein `renames`-Objekt auf oberster Ebene:
`"renames": { "alter-name": "neuer-name", "entfernt": null }`. Den Marketplace-Namen `central-plugins` möglichst nicht
ändern, denn er ist Teil jeder Installation (`plugin@central-plugins`).

## Kompatibilität

Geprüft am 26.12.2026 mit Claude Code 2.1.358 in einer Cloud-Session (Linux, Node 22, eingeschränktes Netzwerk):

| | `impeccable` 4.13.21 | `emil` 1.0.0 | `taste-skill` 2.6.0 |
|---|---|---|---|
| Installation aus diesem Katalog | ok | ok | ok |
| Skripte | Engine-Download, Detektor und Hook-Aufruf ok | keine ausgeführt | Stilwahl, Browser-Prüfung und Stop-Skript ok |
| Größe | 69 Dateien, 3 MB | 41 Dateien, 1 MB | 3.821 Dateien, 130 MB |
| Dauerhafter Kontext | ca. 360 Tokens | ca. 3.500 Tokens | ca. 200 Tokens |

Nicht geprüft: das Hinzufügen über die Oberfläche von claude.ai und das anschließende Laden in einer neuen Session.
Skripte und Hooks wurden direkt aufgerufen, nicht durch eine laufende Claude-Session ausgelöst.

## Einschränkungen

- **Fremder Code:** `impeccable` führt bei Sessionstart, nach Dateiänderungen und am Ende einer Antwort Hooks aus,
  `taste-skill` hat einen Stop-Hook. Der feste Commit verhindert unbemerkte Änderungen, ist aber keine Sicherheitsprüfung.
  Die drei Quellen wurden auf Funktion getestet, nicht vollständig auf Sicherheit untersucht.
- **Nachgeladene Programmdatei:** `impeccable` lädt seine Engine von GitHub Releases. Version und SHA-256-Prüfsummen stehen
  im fixierten Commit, eine ausgetauschte Datei wird abgelehnt.
- **Update-Hinweise von `impeccable`:** Das Plugin kann `npx impeccable update` vorschlagen. Das umgeht den fixierten Commit,
  daher ablehnen und wie oben beschrieben aktualisieren.
- **Keine automatischen Korrekturen:** Auch Sicherheitskorrekturen der Autoren kommen erst nach einer Änderung des `sha` an.
  Löscht ein Autor sein Repository oder den Commit, schlägt die Installation fehl.
- **Netzwerk:** GitHub muss erreichbar sein. Ohne Netzwerkzugriff fehlt `impeccable` die Engine und damit Detektor und Hooks.
- **Überschneidung:** Alle drei Plugins behandeln Frontend-Design, `impeccable` und `taste-skill` reagieren auf ähnliche
  Aufträge und können sich widersprechen. Für ein eindeutiges Ergebnis das gewünschte Plugin im Auftrag nennen.
- **Größe von `taste-skill`:** claude.ai nennt 5.000 Dateien und 200 MB als Grenze pro Plugin. Das Plugin liegt darunter,
  hat aber nicht mehr viel Luft.
- **`bin/`-Ordner:** Plugins mit einem `bin/`-Ordner auf oberster Ebene lassen sich in Chat und Cowork nicht installieren.
  Die drei Plugins haben keinen, bei neuen Plugins darauf achten.
- **Quelltypen auf claude.ai:** Die Dokumentation sagt nicht ausdrücklich, welche `source`-Typen dort unterstützt werden.
  Sollte `impeccable` (`git-subdir`) dort fehlen, `pbakaus/impeccable` ersatzweise als eigenen Marketplace hinzufügen.
  Dann gilt der feste Commit für `impeccable` allerdings nicht.

## Spezifikationen

- [Marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) und [Marketplace-Referenz](https://code.claude.com/docs/en/plugins/marketplace-reference)
- [Plugin-Referenz](https://code.claude.com/docs/en/plugins-reference)
- [Plugins auf claude.ai](https://claude.com/docs/plugins/overview) und [Plattformunterschiede](https://claude.com/docs/plugins/platform-support)
- [Claude Code in der Cloud](https://code.claude.com/docs/en/claude-code-on-the-web)
