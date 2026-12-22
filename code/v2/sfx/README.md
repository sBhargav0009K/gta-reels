# Reel sound effects
Made with earshot (https://github.com/Leonxlnx/earshot, MIT). Its output is free to use, commercially too, no credit needed.
How to place them: see the notes at the top of `../sfx.py`. Rule: 2-5 sound moments per reel, each tied to the picture or the words; voice always wins.
Need a new sound: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`, then `earshot make "a police siren" -o siren.wav`. Use it only if the answer says `clean` and names the right thing. Save as mono 48 kHz 16-bit wav here.
Engine needs: soundfile, scipy.
