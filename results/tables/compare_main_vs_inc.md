Results per benchmark (mean, range over runs; change from main; lower is better unless the result says otherwise):

| benchmark | result | main | incremental | change |
|---|---|---|---|---|
| gen_frag sparse | run time | 0.93 s (0.91-0.95) | 1.05 s (1.03-1.06) | +12% |
|  | final RSS | 52.7 MB (52-54) | 84 MB | +59% |
|  | longest collection | 26.6 ms (23.2-28.3) | 204 ms (191-211) | +668% |
| gen_frag churn | run time | 8.46 s (7.91-9.28) | 3.85 s (3.67-4.01) | -55% |
|  | final RSS | 109 MB (108-109) | 146 MB (146-147) | +35% |
|  | longest collection | 387 ms (318-428) | 863 ms (856-875) | +123% |
|  | full collections | 25 | 1 | -96% |
|  | time in full collections | 6.61 s (6.21-7.28) | 0.86 s (0.86-0.87) | -87% |
| gen_frag churn acyclic | run time | 5.32 s (4.97-5.95) | 3.06 s (2.74-3.57) | -43% |
|  | final RSS | 107 MB | 104 MB (93-110) | -2.5% |
|  | longest collection | 414 ms (383-436) | 279 ms (224-363) | -33% |
|  | full collections | 6 | 1 | -83% |
|  | time in full collections | 1.18 s (1.09-1.31) | 0.28 s (0.22-0.36) | -76% |
| bigcollect | final collection | 194 ms (182-202) | 215 ms (200-225) | +11% |
|  | RSS after collection | 295 MB | 171 MB | -42% |
|  | RSS before collection | 295 MB | 294 MB | -0.3% |
| container | build time | 0.64 s (0.60-0.66) | 0.31 s (0.30-0.33) | -51% |
|  | RSS | 280 MB | 278 MB | -0.7% |
|  | longest collection | 89.8 ms (86.5-91.7) | 15.2 ms (14.6-16.1) | -83% |
| doctree | run time | 8.95 s (8.56-9.31) | 6.12 s (5.84-6.66) | -32% |
|  | peak RSS | 1,178 MB (1,176-1,179) | 1,165 MB (1,139-1,193) | -1.1% |
|  | longest collection | 1,028 ms (1,000-1,081) | 1,236 ms (1,180-1,343) | +20% |
| migrations | run time | 10.4 s (9.66-11.0) | 5.32 s (4.96-5.95) | -49% |
|  | peak RSS | 288 MB (288-288) | 579 MB (579-580) | +101% |
|  | longest collection | 239 ms (229-249) | 109 ms (100-114) | -55% |
|  | largest garbage backlog | 11 objects | 83 objects | +655% |
| deque | run time | 1.02 s (0.96-1.13) | 2.00 s (1.92-2.05) | +97% |
|  | peak RSS | 277 MB (277-277) | 2,871 MB (2,868-2,874) | +937% |
|  | longest collection | 6.07 ms (4.85-8.43) | 111 ms (102-121) | +1724% |
|  | largest garbage backlog | 22,869 objects (22,818-22,910) | 271,434 objects (268,621-276,687) | +1087% |
| bigbuffers 200KB | run time | 0.0394 s (0.0361-0.0449) | 0.12 s (0.11-0.12) | +196% |
|  | peak RSS | 232 MB (225-247) | 2,157 MB (2,157-2,157) | +829% |
|  | longest collection | 1.09 ms (0.83-1.59) | 0.00165 ms (0.00142-0.00208) | -100% |
|  | allocated between collections | 182 MB | 2,000 MB | +1000% |
| bigbuffers 4MB | run time | 0.23 s (0.19-0.25) | 0.11 s (0.10-0.11) | -54% |
|  | peak RSS | 1,552 MB (1,175-1,800) | 2,031 MB (2,031-2,031) | +31% |
|  | longest collection | 0.19 ms (0.16-0.23) | 0.00428 ms (0.00383-0.00471) | -98% |
|  | allocated between collections | 2,000 MB | 2,000 MB | 0% |
| ext_buffers_malloc | throughput (higher is better) | 486,333 ops/s (473,699-511,378) | 358,540 ops/s (333,154-377,596) | -26% |
|  | side-buffer peak | 96.6 MB (94.1-100) | 1,987 MB (1,985-1,989) | +1957% |
|  | longest collection | 39.3 ms (9.98-63.5) | 23.5 ms (16.7-34.2) | -40% |
|  | peak RSS | 149 MB (114-172) | 2,330 MB (2,320-2,343) | +1463% |
|  | GC share | 21.0% (20.6-21.6) | 21.1% (20.9-21.3) | +0.9% |
| ext_buffers_pymem | throughput (higher is better) | 491,373 ops/s (476,028-510,628) | 351,463 ops/s (335,021-369,177) | -28% |
|  | side-buffer peak | 96.6 MB (94.2-99.2) | 1,988 MB (1,987-1,989) | +1958% |
|  | longest collection | 99.3 ms (68.0-117) | 54.4 ms (39.0-69.4) | -45% |
|  | peak RSS | 141 MB (122-171) | 2,321 MB (2,312-2,328) | +1549% |
|  | GC share | 21.6% (21.2-22.0) | 21.7% (21.7-21.8) | +0.7% |
| hidden_refs | throughput (higher is better) | 1,195,830 ops/s (1,160,419-1,243,504) | 941,321 ops/s (917,510-976,110) | -21% |
|  | peak RSS | 306 MB (299-309) | 438 MB (438-438) | +43% |
|  | longest collection | 71.5 ms (70.5-72.8) | 36.5 ms (13.2-51.0) | -49% |
|  | leaked holders | 200,003 | 200,003 | 0% |
|  | GC share | 40.2% (39.9-40.4) | 51.2% (50.2-51.8) | +27% |
| c_globals | throughput (higher is better) | 264,119 ops/s (250,863-274,707) | 252,450 ops/s (227,758-269,084) | -4.4% |
|  | peak RSS | 132 MB (132-132) | 146 MB (146-147) | +11% |
|  | longest collection | 2.99 ms (1.41-4.57) | 8.57 ms (4.23-12.0) | +187% |
|  | p99 collection | 0.35 ms (0.30-0.40) | 4.76 ms (3.81-6.10) | +1269% |
|  | GC share | 5.72% (5.69-5.76) | 10.3% (9.73-10.6) | +80% |
| py_globals | throughput (higher is better) | 261,588 ops/s (243,710-279,676) | 244,063 ops/s (220,936-266,541) | -6.7% |
|  | peak RSS | 132 MB (132-132) | 146 MB (146-146) | +11% |
|  | longest collection | 1.72 ms (1.42-2.21) | 10.8 ms (6.95-13.0) | +528% |
|  | p99 collection | 0.34 ms (0.29-0.41) | 4.78 ms (3.81-5.43) | +1290% |
|  | GC share | 5.69% (5.61-5.83) | 10.0% (9.49-10.5) | +76% |
| event_widgets runaway | throughput (higher is better) | 23,681 ops/s (22,990-24,401) | 24,770 ops/s (23,004-26,693) | +4.6% |
|  | peak RSS | 163 MB (143-197) | 366 MB (337-400) | +125% |
|  | longest collection | 115 ms (99.5-138) | 149 ms (115-189) | +30% |
|  | p99 collection | 97.8 ms (90.3-113) | 105 ms (87.6-116) | +7.8% |
|  | GC share | 99.2% (98.9-99.6) | 95.0% (94.5-95.4) | -4.2% |
