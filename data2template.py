#!/usr/bin/env python

import sys
import datetime
import numpy as np

if not globals().has_key("argv"): argv = sys.argv

if len(argv) < 1:
    raise StandardError, \
    "Syntax: data2template.py datafile1 datafile2 ..."

for idx in range(1, len(argv)):
    # initialize values
    resetIDs = 0;
    natoms=nbonds=nangles=ndihedrals=nimpropers=0;
    print "reading ",argv[idx]
    with open(argv[idx],"r") as f:
        line = f.readline()
        while line:
            line = f.readline()
            linelist = line.strip("\n").split(" ")
            if len(linelist) >= 2 and "atoms" in linelist[1]:
                natoms = int(linelist[0])
                print natoms,"atoms"
            if len(linelist) >= 3 and "atom" in linelist[1] and "types" in linelist[2]:
                natomtypes = int(linelist[0])
                print natomtypes,"atom types"
            if len(linelist) >= 2 and "bonds" in linelist[1]:
                nbonds = int(linelist[0])
                print nbonds,"bonds"
            if len(linelist) >= 3 and "bond" in linelist[1] and "types" in linelist[2]:
                nbondtypes = int(linelist[0])
                print nbondtypes,"bond types"
            if len(linelist) >= 2 and "angles" in linelist[1]:
                nangles = int(linelist[0])
                print nangles,"angles"
            if len(linelist) >= 3 and "angle" in linelist[1] and "types" in linelist[2]:
                nangletypes = int(linelist[0])
                print nangletypes,"angle types"
            if len(linelist) >= 2 and "dihedrals" in linelist[1]:
                ndihedrals = int(linelist[0])
                print ndihedrals,"dihedrals"
            if len(linelist) >= 3 and "dihedral" in linelist[1] and "types" in linelist[2]:
                ndihedraltypes = int(linelist[0])
                print ndihedraltypes,"dihedral types"
            if len(linelist) >= 2 and "impropers" in linelist[1]:
                nimpropers = int(linelist[0])
                print nimpropers,"impropers"
            if len(linelist) >= 3 and "improper" in linelist[1] and "types" in linelist[2]:
                nimpropertypes = int(linelist[0])
                print nimpropertypes,"improper types"
            if len(linelist) >= 4 and "xlo" in linelist[2] and "xhi" in linelist[3]:
                xlo = float(linelist[0])
                xhi = float(linelist[1])
                print "Box x from",xlo,"to",xhi
            if len(linelist) >= 4 and "ylo" in linelist[2] and "yhi" in linelist[3]:
                ylo = float(linelist[0])
                yhi = float(linelist[1])
                print "Box y from",xlo,"to",xhi
            if len(linelist) >= 4 and "zlo" in linelist[2] and "zhi" in linelist[3]:
                zlo = float(linelist[0])
                zhi = float(linelist[1])
                print "Box z from",zlo,"to",zhi
            if len(linelist) >= 1 and "Masses" in linelist[0]:
                line = f.readline()
                print "reading masses..."
                masses = np.zeros((natomtypes))
                for atomtype in range(natomtypes):
                    line = f.readline()
                    linelist = line.strip("\n").split(" ")
                    masses[atomtype] = float(linelist[1])
                #print masses
            if len(linelist) >= 1 and "Atoms" in linelist[0]:
                line = f.readline()
                print "reading atoms section..."
                idlist = np.zeros((natoms,), dtype=int)
                mollist = np.zeros((natoms,), dtype=int)
                typelist = np.zeros((natoms,), dtype=int)
                chargelist = np.zeros((natoms))
                x = np.zeros((natoms))
                y = np.zeros((natoms))
                z = np.zeros((natoms)) 
                for i in range(natoms):
                    line = f.readline()
                    linelist = line.strip("\n").split(" ")
                    #print linelist
                    idlist[i] = int(linelist[0])
                    mollist[i] = int(linelist[1])
                    typelist[i] = int(linelist[2])
                    chargelist[i] = float(linelist[3])
                    x[i] = float(linelist[4])
                    y[i] = float(linelist[5])
                    z[i] = float(linelist[6])
                #mylist = np.array(zip(chargelist,x,y,z))
                #print(mylist)
            if len(linelist) >= 1 and "Bonds" in linelist[0]:
                line = f.readline()
                print "reading bonds section..."
                bondlist = np.zeros((nbonds,4),dtype=int)
                for i in range(nbonds):
                    line = f.readline()
                    linelist = line.strip("\n").split(" ")
                    #print linelist
                    bondlist[i][0] = linelist[0]
                    bondlist[i][1] = linelist[1]
                    bondlist[i][2] = linelist[2]
                    bondlist[i][3] = linelist[3]
            if len(linelist) >= 1 and "Angles" in linelist[0]:
                line = f.readline()
                print "reading angles section..."
                anglelist = np.zeros((nangles,5),dtype=int)
                for i in range(nangles):
                    line = f.readline()
                    linelist = line.strip("\n").split(" ")
                    #print linelist
                    anglelist[i][0] = linelist[0]
                    anglelist[i][1] = linelist[1]
                    anglelist[i][2] = linelist[2]
                    anglelist[i][3] = linelist[3]
                    anglelist[i][4] = linelist[4]
            if len(linelist) >= 1 and "Dihedrals" in linelist[0]:
                line = f.readline()
                print "reading dihedrals section..."
                dihedrallist = np.zeros((ndihedrals,6),dtype=int)
                for i in range(ndihedrals):
                    line = f.readline()
                    linelist = line.strip("\n").split(" ")
                    #print linelist
                    dihedrallist[i][0] = linelist[0]
                    dihedrallist[i][1] = linelist[1]
                    dihedrallist[i][2] = linelist[2]
                    dihedrallist[i][3] = linelist[3]
                    dihedrallist[i][4] = linelist[4]
                    dihedrallist[i][5] = linelist[5]
            if len(linelist) >= 1 and "Improper" in linelist[0]:
                line = f.readline()
                print "reading impropers section..."
                improperlist = np.zeros((nimpropers,6),dtype=int)
                for i in range(nimpropers):
                    line = f.readline()
                    linelist = line.strip("\n").split(" ")
                    #print linelist
                    improperlist[i][0] = linelist[0]
                    improperlist[i][1] = linelist[1]
                    improperlist[i][2] = linelist[2]
                    improperlist[i][3] = linelist[3]
                    improperlist[i][4] = linelist[4]
                    improperlist[i][5] = linelist[5]

    print ""
    resetIDs = max(idlist) > natoms
    minID = 0
    if resetIDs:
        print "max atom ID =",max(idlist),"larger than number of atoms =",natoms
        print "resetting IDs..."
        print "atom IDs   ", idlist
        print "bond #1    ", bondlist[0]
        print "angle #1   ", anglelist[0]
        print "dihedral #1", dihedrallist[0]
        print "improper #1", improperlist[0]
        for newID in range(1, natoms+1):
            oldID = min(i for i in idlist if i > newID)
            oldIDX, = np.where(idlist == oldID)
            #print oldID,'->',newID,"at position",oldIDX
            idlist[oldIDX] = newID
            for i in range(nbonds):
                for j in range (2,4):
                    if bondlist[i][j] == oldID:
                        bondlist[i][j] = newID
            for i in range(nangles):
                for j in range (2,5):
                    if anglelist[i][j] == oldID:
                        anglelist[i][j] = newID
            for i in range(ndihedrals):
                for j in range (2,6):
                    if dihedrallist[i][j] == oldID:
                        dihedrallist[i][j] = newID
            for i in range(nimpropers):
                for j in range (2,6):
                    if improperlist[i][j] == oldID:
                        improperlist[i][j] = newID
        print "... to"
        print "atom IDs   ", idlist
        print "bond #1    ", bondlist[0]
        print "angle #1   ", anglelist[0]
        print "dihedral #1", dihedrallist[0]
        print "improper #1", improperlist[0]

        # writing a datafile with new IDs
        outfile = argv[idx] + '.data'
        header = "! This file was created with data2template.py by Wolfgang Verestek @ IMWF on " + str(datetime.datetime.now())
        print "\nwriting datafile",outfile,"for datafile",argv[idx]
        with open(outfile,"w+") as f:
            f.writelines(header+"\n")
            f.write("\n")
            f.write(str(natoms)+" atoms\n")
            f.write(str(nbonds)+" bonds\n")
            f.write(str(nangles)+" angles\n")
            f.write(str(ndihedrals)+" dihedrals\n")
            f.write(str(nimpropers)+" impropers\n")
            f.write("\n")
            f.write(str(natomtypes)+" atom types\n")
            f.write(str(nbondtypes)+" bond types\n")
            f.write(str(nangletypes)+" angle types\n")
            f.write(str(ndihedraltypes)+" dihedral types\n")
            f.write(str(nimpropertypes)+" improper types\n")
            f.write("\n")
            f.write(str(xlo)+" "+str(xhi)+" xlo xhi\n")
            f.write(str(ylo)+" "+str(yhi)+" ylo yhi\n")
            f.write(str(zlo)+" "+str(zhi)+" zlo zhi\n")
            f.write("\n")
            f.write("Masses\n")
            f.write("\n")
            for i in range(natomtypes):
                f.write(str(i+1)+" "+str(masses[i])+"\n")
            f.write("\n")
            f.write("Atoms # full\n")
            f.write("\n")
            line =  np.column_stack((idlist,mollist,typelist,chargelist,x,y,z))
            ind = np.argsort(line[:,0])
            line = line[ind]
            #print line
            np.savetxt(f,line,fmt="%d %d %d %f %f %f %f")
                
            f.write("\n")
            f.write("Bonds\n")
            f.write("\n")
            np.savetxt(f,bondlist,fmt="%d")   
            
            f.write("\n")
            f.write("Angles\n")
            f.write("\n")
            np.savetxt(f,anglelist,fmt="%d")
            
            f.write("\n")
            f.write("Dihedrals\n")
            f.write("\n")
            np.savetxt(f,dihedrallist,fmt="%d")
            
            f.write("\n")
            f.write("Impropers\n")
            f.write("\n")
            np.savetxt(f,improperlist,fmt="%d")
    else:
        print "max atom ID =",max(idlist),"= number of atoms =",natoms
        print "continuing without resetting IDs"

    print ""
    outfile = argv[idx] + '.template'
    header = "! This file was created with data2template.py by Wolfgang Verestek @ IMWF on " + str(datetime.datetime.now())
    print "writing template",outfile,"for datafile",argv[idx]
    with open(outfile,"w+") as f:
        f.writelines(header+"\n")
        f.write("\n")
        f.write(str(natoms)+" atoms\n")
        f.write(str(nbonds)+" bonds\n")
        f.write(str(nangles)+" angles\n")
        f.write(str(ndihedrals)+" dihedrals\n")
        f.write(str(nimpropers)+" impropers\n")
        f.write("\n")
        f.write("Coords\n")
        f.write("\n")
        line =  np.column_stack((idlist,x,y,z))
        ind = np.argsort(line[:,0])
        line = line[ind]
        np.savetxt(f,line,fmt="%d %f %f %f")

        f.write("\n")
        f.write("Types\n")
        f.write("\n")
        line =  np.column_stack((idlist,typelist))
        ind = np.argsort(line[:,0])
        line = line[ind]
        np.savetxt(f,line,fmt="%d %d")

        f.write("\n")
        f.write("Charges\n")
        f.write("\n")
        line =  np.column_stack((idlist,chargelist))
        ind = np.argsort(line[:,0])
        line = line[ind]
        np.savetxt(f,line,fmt="%d %f")
            
        f.write("\n")
        f.write("Bonds\n")
        f.write("\n")
        np.savetxt(f,bondlist,fmt="%d")   
            
        f.write("\n")
        f.write("Angles\n")
        f.write("\n")
        np.savetxt(f,anglelist,fmt="%d")
        
        f.write("\n")
        f.write("Dihedrals\n")
        f.write("\n")
        np.savetxt(f,dihedrallist,fmt="%d")

        f.write("\n")
        f.write("Impropers\n")
        f.write("\n")
        np.savetxt(f,improperlist,fmt="%d")

            
