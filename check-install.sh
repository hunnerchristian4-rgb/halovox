#!/bin/bash
# Verify HALOVOX free plugins are installed (user or system AU folders).
for p in "Auburn Sounds Graillon 3" "TDR Nova" "FETish" "LALA" "Rare" "IVGI2" \
         "TAL-Reverb-4" "ValhallaSupermassive" "CHOWTapeModel" "LoudMax" "OTT" \
         "TDR Kotelnikov" "TDR Molotok" "TDR VOS SlickEQ" "Youlean Loudness Meter 2"; do
  if [ -d "$HOME/Library/Audio/Plug-Ins/Components/$p.component" ] || \
     [ -d "/Library/Audio/Plug-Ins/Components/$p.component" ]; then
    echo "OK      $p"
  else
    echo "MISSING $p  (see PLUGINS.md)"
  fi
done
