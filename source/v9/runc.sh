. ./env7.sh; W="$(cygpath -m "$PWD")"; rm -rf out9 new9; mkdir -p out9 new9
timeout 110 /c/Users/YOURNAME/anaconda3/python.exe -X utf8 serve.py "C:/Users/YOURNAME/Downloads/PROJECT-OASIS-0-16-15-Windows-x64/PROJECT OASIS.exe" patch9.py build7.js $W/out9 p=C:/Users/YOURNAME/Desktop/Output/CarMods/M2-F87-Cypher/2019_bmw_m2_painted.oasis pages=$W/coupe.pages points=$W/points.json smooth=$W/smooth.json 2>&1 | cut -c1-900
[ -f out9/cypher.zip ] && unzip -q -j -o out9/cypher.zip 'mods/stream/cypher/*' -d new9; ls -la new9 out9 | grep -v edge
