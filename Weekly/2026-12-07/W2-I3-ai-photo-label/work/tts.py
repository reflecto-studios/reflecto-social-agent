"""Generate speech with edge-tts (run with py). Usage: py tts.py <voice> <rate> <pitch> <out.mp3> <text>"""
import asyncio, sys, edge_tts
v, rate, pitch, out, text = sys.argv[1:6]
asyncio.run(edge_tts.Communicate(text, v, rate=rate, pitch=pitch).save(out))
