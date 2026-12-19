set -e
Q=tmp/pdfs
P=/opt/homebrew/Caskroom/miniconda/base/envs/General/bin/python
cp *.tex $Q/independent/
cp -R figures $Q/independent/
cp tools/chapter.py $Q/independent/tools/
for i in {1..14};do
  echo "Chapter $i"
  $P $Q/independent/tools/chapter.py "$i" > $Q/independent/out$i 2>&1 || { tail -15 $Q/independent/out$i;exit 1; }
  grep -Ei 'warning|error' $Q/independent/out$i || true
done
