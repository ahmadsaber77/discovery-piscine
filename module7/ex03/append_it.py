#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")

else:
    for word in sys.argv[1:]:
        # if word.endswith("ism"):
        #     continue
        if len(word)  - word.find("ism") == 3:
            continue
                

        print(word + "ism")
