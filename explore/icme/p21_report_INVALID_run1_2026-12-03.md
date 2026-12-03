> **KHÔNG HỢP LỆ, không dùng để quyết định hay trích dẫn.** Lượt chạy 1 (Kaggle, 2026-12-02) dùng bộ lấy frame có lỗi: mỗi clip thành [frame đầu] + 15 × [frame cuối] thay vì 16 frame trải đều (xem §7 của `p21_prereg.md`, amendment 1). Một clip (1047_IEO_FEA_LO) có frame đầu và cuối đều đen nên khoảng cách do nhiễu bằng 0 và L = ±∞ trên CREMA-D. File giữ lại để minh bạch.

# P21: does latent prediction discard weak and brief facial affect? (scored once by p21_score.py)

## Decisions

- **C1: FAIL**
- **C1 attribution (matched image pair, same sign): False**
- **C1b: NOT SUPPORTED**
- **C2: FAIL**
- **C3: FAIL**

## Details

```json
{
 "C1": {
  "cremad VJ-VM": {
   "est": -Infinity,
   "ci": [
    NaN,
    0.12919956849677428
   ],
   "actors": 85,
   "pairs": 425,
   "d_low": -Infinity,
   "d_high": 0.7478738054897683
  },
  "cremad IJ-MH": {
   "est": Infinity,
   "ci": [
    -0.03311896455886536,
    NaN
   ],
   "actors": 85,
   "pairs": 425,
   "d_low": Infinity,
   "d_high": 3.350234695894824
  },
  "cremad VJ-CL": {
   "est": -Infinity,
   "ci": [
    NaN,
    0.19177200876196993
   ],
   "actors": 85,
   "pairs": 425,
   "d_low": -Infinity,
   "d_high": -0.5447292756650777
  },
  "cremad VM-CL": {
   "est": NaN,
   "ci": [
    NaN,
    NaN
   ],
   "actors": 85,
   "pairs": 425,
   "d_low": -1.2333815909263857,
   "d_high": -1.292603081154846
  },
  "ravdess VJ-VM": {
   "est": 0.10831500313634497,
   "ci": [
    0.002910859468809421,
    0.2053085102941211
   ],
   "actors": 24,
   "pairs": 672,
   "d_low": 1.2961761853575209,
   "d_high": 1.1878611822211758
  },
  "ravdess IJ-MH": {
   "est": -0.002786576969366026,
   "ci": [
    -0.07013051536235687,
    0.058649117936568386
   ],
   "actors": 24,
   "pairs": 672,
   "d_low": 3.555204430951538,
   "d_high": 3.5579910079209034
  },
  "ravdess VJ-CL": {
   "est": 0.16342004558164538,
   "ci": [
    0.04980101781425092,
    0.2622632296771848
   ],
   "actors": 24,
   "pairs": 672,
   "d_low": -0.5666776904442751,
   "d_high": -0.7300977360259205
  },
  "ravdess VM-CL": {
   "est": 0.05510504244530042,
   "ci": [
    -0.017134574052569598,
    0.12409136069781264
   ],
   "actors": 24,
   "pairs": 672,
   "d_low": -1.862853875801796,
   "d_high": -1.9179589182470962
  }
 },
 "C2": {
  "cremad": {
   "est": NaN,
   "ci": [
    NaN,
    NaN
   ],
   "actors": 85,
   "pairs": 425,
   "gap_profile": {
    "VJ": [
     Infinity,
     Infinity,
     Infinity,
     Infinity,
     -0.4104144422745241,
     -0.2941878595549745
    ],
    "VM": [
     Infinity,
     -0.23373121056194018,
     Infinity,
     -0.2993827175706508,
     -0.31424216999445154,
     Infinity
    ]
   }
  },
  "ravdess": {
   "est": 0.14604090827940427,
   "ci": [
    0.03229678994488459,
    0.254741215803666
   ],
   "actors": 24,
   "pairs": 672,
   "gap_profile": {
    "VJ": [
     -0.17986753524103002,
     -0.19680482039300223,
     -0.19704259712683247,
     -0.2551556257431661,
     -0.1902156550481823,
     -0.1067371158447857
    ],
    "VM": [
     -0.1394709437014478,
     -0.13923333798296447,
     -0.14907508146208628,
     -0.16720766526335043,
     -0.1820867625487974,
     -0.21505211898113066
    ]
   }
  }
 },
 "C3": {
  "cremad": {
   "VJ sel-last @LO": {
    "est": 0.03764705882352941,
    "ci": [
     -0.004705882352941176,
     0.08
    ],
    "actors": 85,
    "n": 425
   },
   "VJ sel-last @HI": {
    "est": 0.007058823529411765,
    "ci": [
     -0.03058823529411765,
     0.04470588235294118
    ],
    "actors": 85,
    "n": 425
   },
   "VJ rand-last @LO": {
    "est": 0.02588235294117647,
    "ci": [
     -0.01411764705882353,
     0.06588235294117648
    ],
    "actors": 85,
    "n": 425
   },
   "VJ rand-last @HI": {
    "est": -0.023529411764705882,
    "ci": [
     -0.05647058823529412,
     0.009411764705882352
    ],
    "actors": 85,
    "n": 425
   },
   "acc VJ last @HI": {
    "est": 0.6423529411764706,
    "n": 425
   },
   "acc VJ last @LO": {
    "est": 0.4752941176470588,
    "n": 425
   },
   "acc VJ last @MD": {
    "est": 0.5411764705882353,
    "n": 425
   },
   "acc VJ last @XX": {
    "est": 0.35294117647058826,
    "n": 85
   },
   "acc VJ sel @HI": {
    "est": 0.6494117647058824,
    "n": 425
   },
   "acc VJ sel @LO": {
    "est": 0.5129411764705882,
    "n": 425
   },
   "acc VJ sel @MD": {
    "est": 0.5458823529411765,
    "n": 425
   },
   "acc VJ sel @XX": {
    "est": 0.3176470588235294,
    "n": 85
   },
   "acc VJ rand @HI": {
    "est": 0.6188235294117647,
    "n": 425
   },
   "acc VJ rand @LO": {
    "est": 0.5011764705882353,
    "n": 425
   },
   "acc VJ rand @MD": {
    "est": 0.5529411764705883,
    "n": 425
   },
   "acc VJ rand @XX": {
    "est": 0.32941176470588235,
    "n": 85
   },
   "VM sel-last @LO": {
    "est": -0.011764705882352941,
    "ci": [
     -0.05411764705882353,
     0.02823529411764706
    ],
    "actors": 85,
    "n": 425
   },
   "VM sel-last @HI": {
    "est": 0.04,
    "ci": [
     0.0,
     0.07535294117647026
    ],
    "actors": 85,
    "n": 425
   },
   "VM rand-last @LO": {
    "est": -0.01411764705882353,
    "ci": [
     -0.05411764705882353,
     0.02588235294117647
    ],
    "actors": 85,
    "n": 425
   },
   "VM rand-last @HI": {
    "est": 0.002352941176470588,
    "ci": [
     -0.03294117647058824,
     0.04
    ],
    "actors": 85,
    "n": 425
   },
   "acc VM last @HI": {
    "est": 0.6,
    "n": 425
   },
   "acc VM last @LO": {
    "est": 0.5529411764705883,
    "n": 425
   },
   "acc VM last @MD": {
    "est": 0.5694117647058824,
    "n": 425
   },
   "acc VM last @XX": {
    "est": 0.4,
    "n": 85
   },
   "acc VM sel @HI": {
    "est": 0.64,
    "n": 425
   },
   "acc VM sel @LO": {
    "est": 0.5411764705882353,
    "n": 425
   },
   "acc VM sel @MD": {
    "est": 0.5411764705882353,
    "n": 425
   },
   "acc VM sel @XX": {
    "est": 0.36470588235294116,
    "n": 85
   },
   "acc VM rand @HI": {
    "est": 0.6023529411764705,
    "n": 425
   },
   "acc VM rand @LO": {
    "est": 0.5388235294117647,
    "n": 425
   },
   "acc VM rand @MD": {
    "est": 0.5435294117647059,
    "n": 425
   },
   "acc VM rand @XX": {
    "est": 0.36470588235294116,
    "n": 85
   },
   "VJ selected layers": [
    0,
    4
   ]
  },
  "ravdess": {
   "VJ sel-last @normal": {
    "est": 0.006510416666666667,
    "ci": [
     -0.013020833333333334,
     0.026041666666666668
    ],
    "actors": 24,
    "n": 768
   },
   "VJ sel-last @strong": {
    "est": 0.020833333333333332,
    "ci": [
     -0.008928571428571428,
     0.05357142857142857
    ],
    "actors": 24,
    "n": 672
   },
   "VJ rand-last @normal": {
    "est": 0.006510416666666667,
    "ci": [
     -0.013020833333333334,
     0.026041666666666668
    ],
    "actors": 24,
    "n": 768
   },
   "VJ rand-last @strong": {
    "est": 0.020833333333333332,
    "ci": [
     -0.008928571428571428,
     0.05357142857142857
    ],
    "actors": 24,
    "n": 672
   },
   "acc VJ last @normal": {
    "est": 0.4322916666666667,
    "n": 768
   },
   "acc VJ last @strong": {
    "est": 0.43154761904761907,
    "n": 672
   },
   "acc VJ sel @normal": {
    "est": 0.4388020833333333,
    "n": 768
   },
   "acc VJ sel @strong": {
    "est": 0.4523809523809524,
    "n": 672
   },
   "acc VJ rand @normal": {
    "est": 0.4388020833333333,
    "n": 768
   },
   "acc VJ rand @strong": {
    "est": 0.4523809523809524,
    "n": 672
   },
   "VM sel-last @normal": {
    "est": -0.010416666666666666,
    "ci": [
     -0.037760416666666664,
     0.016927083333333332
    ],
    "actors": 24,
    "n": 768
   },
   "VM sel-last @strong": {
    "est": 0.011904761904761904,
    "ci": [
     -0.00744047619047619,
     0.03125
    ],
    "actors": 24,
    "n": 672
   },
   "VM rand-last @normal": {
    "est": -0.010416666666666666,
    "ci": [
     -0.037760416666666664,
     0.016927083333333332
    ],
    "actors": 24,
    "n": 768
   },
   "VM rand-last @strong": {
    "est": 0.011904761904761904,
    "ci": [
     -0.00744047619047619,
     0.03125
    ],
    "actors": 24,
    "n": 672
   },
   "acc VM last @normal": {
    "est": 0.4635416666666667,
    "n": 768
   },
   "acc VM last @strong": {
    "est": 0.47470238095238093,
    "n": 672
   },
   "acc VM sel @normal": {
    "est": 0.453125,
    "n": 768
   },
   "acc VM sel @strong": {
    "est": 0.48660714285714285,
    "n": 672
   },
   "acc VM rand @normal": {
    "est": 0.453125,
    "n": 768
   },
   "acc VM rand @strong": {
    "est": 0.48660714285714285,
    "n": 672
   },
   "VJ selected layers": [
    4
   ]
  }
 },
 "C1b": {
  "est": -0.0963110622719917,
  "ci": [
   -0.275982159265552,
   0.06553149898851182
  ],
  "actors": 85,
  "pairs": 425,
  "vj_minus_vm_by_k": {
   "2": 0.05233187102155276,
   "4": 0.054322857522236215,
   "8": 0.18255775288107584,
   "16": 0.14864293329354444
  }
 }
}
```
