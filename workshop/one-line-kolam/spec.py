from best import *; import numpy as np
for m,n in [(1,5),(2,3),(2,4),(3,3),(3,4),(4,4),(3,5),(4,5),(5,5)]:
    p=fmpz_mat(lap(rect(m,n))).charpoly(); c,f=p.factor()
    print(f'{m}x{n}', '  '.join(f'({g})^{k}' for g,k in f))
    w=np.linalg.eigvals(np.array(lap(rect(m,n)),float)); mu=(w-2)**2
    # guess: (2-lambda)^2 = combination of cosines
    print('   (l-2)^2 :',np.round(np.sort_complex(mu),4)[:: 2 if len(mu)<30 else 3])
