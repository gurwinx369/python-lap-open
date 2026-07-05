from clapDetector import ClapDetector, printDeviceInfo

print("""
      --------------------------------
      Listening to the system's microphone.
      --------------------------------
      """)
printDeviceInfo()

thresholdBias = 6000
lowcut=200               #< increase this to make claps detection more strict 
highcut=3200             #< decrease this to make claps detection more strict
clapDetector = ClapDetector(inputDevice=-1, logLevel=10)
clapDetector.initAudio()
print("[Running]: script is running to listen the clap detection")

def detect_double_clap():
   try:
         audioData = clapDetector.getAudio()

         result = clapDetector.run(thresholdBias=thresholdBias, lowcut=lowcut, highcut=highcut, audioData=audioData)
         return len(result) == 2   #< amount of claps detected (1 is single-clap, 2 is double-clap, etc)
         
   except KeyboardInterrupt:
      print("Exited gracefully")
   except Exception as e:
      print(f"error: {e}")