from netCDF4 import Dataset
import numpy as np
import os

def test_file(filename):

    path = os.path.join('6903574_updated/profiles', filename)
    if os.path.exists(path):
        nc = Dataset(path, 'r', format='NETCDF4')
        
        doxy = nc.variables['DOXY'][:]
        doxy_adjusted = nc.variables['DOXY_ADJUSTED'][:]

        # Check that masks are equal
        if not np.array_equal(np.ma.getmaskarray(doxy), np.ma.getmaskarray(doxy_adjusted)):
            print(f'{filename}: masks not equal')
            print(doxy)
            print(doxy_adjusted)
            exit()
        
        # Check that the difference between the populated array values is roughly 2
        diff = doxy_adjusted - doxy
        round_function = np.vectorize(lambda x: round(x) == 2)
        rounded = round_function(diff)

        if not rounded.all():
            print(f'{filename}: Not all values are 2')
            print(doxy)
            print(doxy_adjusted)
            print(diff)
            exit()



for i in range(1, 201):
    dfile = f'BD6903574_{i:03d}D.nc'
    test_file(dfile)

    afile = f'BD6903574_{i:03d}.nc'
    test_file(afile)
