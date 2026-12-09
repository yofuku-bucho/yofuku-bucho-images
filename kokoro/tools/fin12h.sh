# 新フック型（冒頭の静止カードなし）: 0秒目から3Dが動き（ズームイン）、問いの帯を重ねる。他は fin12n.sh と同じ。
set -e
W=/tmp/k3d/why2; B=/mnt/project-files/kokoro/posts; R=/home/user/yofuku-bucho-images
cd $W
for s in "$@"; do mkdir -p $W/v12_$s
 ffmpeg -nostdin -v error -y -i src2/$s.mp4 -loop 1 -t 1.9 -i ${s}_hook.png -loop 1 -t 2.45 -i ${s}_why_a.png -loop 1 -t 0.5 -i ${s}_card2.png -filter_complex "[0:v]trim=0:16.3,setpts=(PTS-STARTPTS)/1.8,fps=30,scale=w='trunc(1080*(1+0.18*max(0,1-t/1.9))/2)*2':h='trunc(1920*(1+0.18*max(0,1-t/1.9))/2)*2':eval=frame,crop=1080:1920,format=yuv420p[a];[1:v]fps=30,format=rgba,fade=t=out:st=1.6:d=0.3:alpha=1[c];[a][c]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1[a2];[2:v]fps=30,scale=1080:1920,format=yuv420p,setsar=1[w];[3:v]fps=30,scale=1080:1920,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.2[e];[a2][w][e]concat=n=3:v=1:a=0[v]" -map "[v]" -r 30 -c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart v12_$s/v.mp4
 python3 addaudio12.py v12_$s/v.mp4 v12_$s/bgm.mp4
 mkdir -p $B/$s $R/kokoro/posts/$s
 python3 /tmp/tts/narrate12.py $s $W/v12_$s/bgm.mp4 $B/$s/reel.mp4
 python3 -c "from PIL import Image;Image.open('${s}_card2.png').convert('RGB').save('$B/$s/reel_cover.jpg',quality=92)"
 cp /tmp/k3d/cap/$s.txt $B/$s/caption.txt; cp $B/$s/reel.mp4 $B/$s/reel_cover.jpg $B/$s/caption.txt $R/kokoro/posts/$s/
done
echo ok
