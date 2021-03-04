# -*- coding: utf-8 -*-
"""
Created on Wed Mar  3 19:47:56 2021

@author: nick
"""
import os
import pandocfilters
import shutil
import subprocess

oldDir = r'C:\Users\nicke\Downloads\Protocols'
newDir = r'C:\Users\nicke\Downloads\newProtocols'

if os.path.exists(newDir):
    shutil.rmtree(newDir)
os.mkdir(newDir)


def convert(inpu: str, out: str):
    proc = subprocess.Popen(f"pandoc -s \"{inpu}\" -o \"{out}\"", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out, err = proc.communicate()
    print(f"Output: {out}")
    print(f"Error:{err}")

for root, folders, files in os.walk(oldDir):
    newRoot = os.path.join(newDir, root[len(oldDir)+1:])
    if not os.path.exists(newRoot):
        os.mkdir(newRoot)
    for file in files:
        fName, ext = os.path.splitext(file)
        if ext == '.docx':
            print(f"Converting {fName}{ext}")
            convert(os.path.join(root, file), os.path.join(newRoot, f'{fName}.md'))
        elif ext == '.pdf':
            shutil.copy(os.path.join(root, file), os.path.join(newRoot, file))
        else:
            print(f"Unsupported extension: {ext}")