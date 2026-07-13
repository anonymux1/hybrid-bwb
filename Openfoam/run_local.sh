#!/bin/bash
# Ensure OpenFOAM environment is sourced
if [ -f /usr/lib/openfoam/openfoam2312/etc/bashrc ]; then
    source /usr/lib/openfoam/openfoam2312/etc/bashrc
elif [ -f /usr/lib/openfoam/openfoam2512/etc/bashrc ]; then
    source /usr/lib/openfoam/openfoam2512/etc/bashrc
fi

# Define source and local run directories
SRC_DIR="/mnt/f/3D/Analyses/Hybrid BWB/Openfoam"
RUN_DIR="/tmp/Openfoam"

echo "Setting up local run directory at $RUN_DIR..."
rm -rf "$RUN_DIR"
mkdir -p "$RUN_DIR"
cp -r "$SRC_DIR/system" "$RUN_DIR/"
cp -r "$SRC_DIR/constant" "$RUN_DIR/"
cp -r "$SRC_DIR/0.orig" "$RUN_DIR/0"

cd "$RUN_DIR"

# Scale STL from millimeters (Fusion 360 output units) to meters (OpenFOAM units)
echo "Scaling STL to meters..."
surfaceTransformPoints -read-scale 0.001 constant/triSurface/aircraft.stl constant/triSurface/aircraft_scaled.stl > log.bwb.mesh 2>&1
mv constant/triSurface/aircraft_scaled.stl constant/triSurface/aircraft.stl >> log.bwb.mesh 2>&1

# Run meshing steps
echo "Running surfaceFeatureExtract..."
surfaceFeatureExtract >> log.bwb.mesh 2>&1

echo "Running blockMesh..."
blockMesh >> log.bwb.mesh 2>&1

# 1. Decompose background mesh for parallel snappyHexMesh
echo "Decomposing background mesh for 6 cores..."
decomposePar -force >> log.bwb.mesh 2>&1

echo "Running snappyHexMesh in parallel..."
mpirun -np 6 snappyHexMesh -overwrite -parallel >> log.bwb.mesh 2>&1

# 2. Reconstruct the parallel mesh to serial
echo "Reconstructing mesh..."
reconstructParMesh -constant >> log.bwb.mesh 2>&1

# Run topoSet to create cellSet and cellZone for actuator disk
echo "Running topoSet to define actuator disk cellZone..."
topoSet >> log.bwb.mesh 2>&1

# 3. Delete old processor directories
echo "Cleaning old processor directories..."
rm -rf processor*

# 4. Decompose the final mesh and fields with the 'aircraft' patch
echo "Decomposing final mesh and fields..."
decomposePar -force >> log.bwb.mesh 2>&1

# Initialize flow field in parallel
echo "Running potentialFoam in parallel..."
mpirun -np 6 potentialFoam -writephi -parallel >> log.bwb.mesh 2>&1

# Run RANS solver in parallel
echo "Running simpleFoam solver in parallel on 6 cores..."
mpirun -np 6 simpleFoam -parallel > log.bwb.simpleFoam 2>&1

# Reconstruct case for post-processing
echo "Reconstructing case..."
reconstructPar -latestTime >> log.bwb.mesh 2>&1

# Copy log files and forces back to Windows source directory
echo "Copying results back to Windows directory..."
cp log.bwb.mesh "$SRC_DIR/"
cp log.bwb.simpleFoam "$SRC_DIR/"
if [ -d postProcessing ]; then
    cp -r postProcessing "$SRC_DIR/"
fi

echo "OpenFOAM run finished!"
