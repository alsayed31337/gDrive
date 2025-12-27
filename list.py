from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
import os
import threading
from queue import Queue

worker = []
file_lock = threading.Lock()
q = Queue()
gauth = GoogleAuth()
gauth.LocalWebserverAuth()

def getList(id, prevpath=None):
  drive = GoogleDrive() 
  file_list = drive.ListFile({'q': "'" + id + "' in parents and trashed=false"}).GetList()
  for file1 in file_list:
    id = file1["id"]
    title = file1['title'].replace("/", "_")
    mimetype = file1["mimeType"]
    print('title: %s, id: %s, mimetype: %s' % (title, id, mimetype))  
    if mimetype == "application/vnd.google-apps.folder":
      orgpath = "./toFind" if prevpath == None else prevpath + "/"
      path = os.path.join(orgpath, title)
      if not os.path.isdir(path):
        os.mkdir(path)
      getList(id, path)
    elif not mimetype == "application/vnd.google-apps.shortcut":
      # worker.append([[id, title], orgpath])
      try:
        orgpath = "./toFind" if prevpath == None else prevpath + "/"
        if not os.path.isfile(f"{orgpath}/{title}"):
          file2 = drive.CreateFile({'id': id})
          file2.GetContentFile(f"{orgpath}/{title}")
      except:
        pass
          
    # print(dir(file1))
    # print(file1)
  

getList(input("id:\n"))


# def download(worker):
#   pass


# def threader():
# 	while True:
# 		worker = q.get()
# 		download(worker)
# 		q.task_done()


# for _ in range(5):
# 	t = threading.Thread(target=threader)
# 	t.daemon = True
# 	t.start()


# def main():
# 	q.put(worker)
# 	q.join()