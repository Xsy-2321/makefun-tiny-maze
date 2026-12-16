import os
ii = os.getenv("MAKEFUN_INPUT_DIR", "/input")
iii = os.listdir(ii)[0]
iiii = iter(open(ii + "/" + iii).read().split())
ii = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
iiiii = open(ii + "/" + iii[:-2] + "out", "w")
for iiiiii in range(int(next(iiii))):
    iiiiiii, iiiiiiii = int(next(iiii)), int(next(iiii))
    iiiiiiii = iiiiiiii + 2
    iiiiiiiii = "#" * iiiiiiii + "".join("#" + next(iiii) + "#" for iiiiii in range(iiiiiii)) + "#" * iiiiiiii
    iiiiiiiiii = [-1] * len(iiiiiiiii)
    iiiiiiiiii[iiiiiiiii.find("S")] = 0
    iiiiiiiiiii = [iiiiiiiii.find("S")]
    for iiiiiii in iiiiiiiiiii:
        for iiiiii in iiiiiii - iiiiiiii, iiiiiii + iiiiiiii, iiiiiii - 1, iiiiiii + 1:
            if iiiiiiiii[iiiiii] > "#" and iiiiiiiiii[iiiiii] == -1:
                iiiiiiiiii[iiiiii] = iiiiiiiiii[iiiiiii] + 1
                iiiiiiiiiii += [iiiiii]
    print(iiiiiiiiii[iiiiiiiii.find("E")], file=iiiii)
