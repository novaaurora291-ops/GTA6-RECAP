import subprocess,sys
subprocess.Popen([sys.executable,r'D:\GTA6_Recap\cg_thumbs.py']+sys.argv[1:],creationflags=0x00000008|0x00000200,stdout=open(r'D:\GTA6_Recap\thumbnails_chatgpt_stdout.txt','w'),stderr=subprocess.STDOUT)
print('started')
