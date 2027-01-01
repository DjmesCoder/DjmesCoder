# tailpipe crops keep the AI-made badge and licence plate out of frame
T1="crop=iw*0.72:ih*0.72:iw*0.24:ih*0.24,"; T2="crop=iw*0.55:ih*0.55:iw*0.28:ih*0.34,"
T4="crop=iw*0.6:ih*0.6:iw*0.36:0,"
# swaps blue and red so the squeezed air turns hot orange
T6="crop=iw*0.8:ih*0.8:iw*0.12:ih*0.1,colorchannelmixer=rr=0:rb=1:br=1:bb=0,"
seg 01a s01 0 2.6 1.0 &
seg 01b s01 2.6 2.76 4.33 &
seg 02a s03a 0 1.5 2.03 "$T1" &
seg 02b s02 0 3.7 3.54 &
wait
seg 03a s03a 1.5 1.4 1.86 "$T2" &
seg 03b s03b 0 1.5 1.1 &
seg 03c s01 2.6 1.3 1.2 &
seg 04a s04 0 2.5 2.4 &
seg 04b s04 2.5 2.8 2.43 "$T4" &
wait
seg 05 s05 0 5.0 4.6 &
seg 06a s06 0 3.3 3.2 &
seg 06b s06 3.3 2.0 2.05 "$T6" &
seg 07 s07 0 5.3 5.2 &
seg 08 s08 0 5.3 5.01 &
wait
seg 09a s02 3.9 1.45 1.95 &
seg 09b s09 0 2.9 4.01 &
seg 10a s01 0 2.6 0.9 &
seg 10b s01 2.6 2.76 3.66 &
wait
ORDER="01a 01b 02a 02b 03a 03b 03c 04a 04b 05 06a 06b 07 08 09a 09b 10a 10b"
