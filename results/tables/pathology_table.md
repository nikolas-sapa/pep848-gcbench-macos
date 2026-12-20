| benchmark | metric | main (fork) | incremental | legacy option | inc/main |
|---|---|---|---|---|---|
| deque | peak_rss_mb | 277.0 | 2,871.4 | 415.7 | 10.37x |
| deque | backlog_max | 22,869.3 | 271,434.0 | 35,996.3 | 11.87x |
| deque | gc_max_ms | 6.07 | 110.7 | 9.33 | 18.24x |
| deque | wall_s | 1.02 | 2.00 | 1.04 | 1.97x |
| bigbuffers 200KB | peak_rss_mb | 232.2 | 2,156.9 | 1,895.4 | 9.29x |
| bigbuffers 200KB | gc_ms_max | 1.09 | 0.00 | 0.62 | 0.00x |
| bigbuffers 200KB | wall_s | 0.04 | 0.12 | 0.18 | 2.96x |
| bigbuffers 4MB | peak_rss_mb | 1,552.3 | 2,031.2 | 1,127.9 | 1.31x |
| bigbuffers 4MB | gc_ms_max | 0.19 | 0.00 | 8.94 | 0.02x |
| bigbuffers 4MB | wall_s | 0.23 | 0.11 | 0.11 | 0.46x |
| migrations | peak_rss_mb | 287.9 | 579.2 | 375.5 | 2.01x |
| migrations | backlog_max | 11.0 | 83.0 | 25.0 | 7.55x |
| migrations | gc_max_ms | 239.2 | 108.8 | 284.0 | 0.45x |
| migrations | wall_s | 10.4 | 5.32 | 5.46 | 0.51x |
| doctree | peak_rss_mb | 1,178.0 | 1,164.9 | 1,189.0 | 0.99x |
| doctree | gc_max_ms | 1,027.7 | 1,235.6 | 644.7 | 1.20x |
| doctree | wall_s | 8.95 | 6.12 | 5.43 | 0.68x |
| ext_buffers_malloc | rss_peak_mb | 149.1 | 2,329.9 | 288.7 | 15.63x |
| ext_buffers_malloc | side_peak_mb | 96.6 | 1,987.2 | 196.2 | 20.57x |
| ext_buffers_malloc | gc_ms_max | 39.3 | 23.5 | 21.9 | 0.60x |
| ext_buffers_malloc | ops_per_s | 486,333.1 | 358,539.8 | 389,870.8 | 0.74x |
| ext_buffers_pymem | rss_peak_mb | 140.7 | 2,320.8 | 288.8 | 16.49x |
| ext_buffers_pymem | side_peak_mb | 96.6 | 1,987.9 | 196.1 | 20.58x |
| ext_buffers_pymem | gc_ms_max | 99.3 | 54.4 | 5.32 | 0.55x |
| ext_buffers_pymem | ops_per_s | 491,372.7 | 351,463.2 | 388,397.2 | 0.72x |
| gen_frag sparse | gc_ms_max | 26.6 | 203.9 | 30.5 | 7.68x |
| gen_frag sparse | wall_s | 0.93 | 1.05 | 0.88 | 1.12x |
| gen_frag sparse | final_rss_mb | 52.7 | 84.0 | 53.7 | 1.59x |
| gen_frag churn | gc_ms_max | 387.5 | 863.1 | 715.9 | 2.23x |
| gen_frag churn | wall_s | 8.46 | 3.85 | 3.50 | 0.45x |
| gen_frag churn | final_rss_mb | 108.7 | 146.3 | 307.0 | 1.35x |
| gen_frag churn acyclic | gc_ms_max | 414.0 | 279.2 | 456.3 | 0.67x |
| gen_frag churn acyclic | wall_s | 5.32 | 3.06 | 3.82 | 0.57x |
| gen_frag churn acyclic | final_rss_mb | 107.0 | 104.3 | 129.0 | 0.98x |
| hidden_refs | rss_peak_mb | 305.8 | 438.2 | 313.8 | 1.43x |
| hidden_refs | gc_ms_max | 71.5 | 36.5 | 86.0 | 0.51x |
| hidden_refs | ops_per_s | 1,195,830.3 | 941,320.8 | 1,071,118.4 | 0.79x |
| c_globals | rss_peak_mb | 131.9 | 146.3 | 132.3 | 1.11x |
| c_globals | gc_ms_max | 2.99 | 8.57 | 2.94 | 2.87x |
| c_globals | ops_per_s | 264,118.8 | 252,450.3 | 279,289.6 | 0.96x |
| py_globals | rss_peak_mb | 132.0 | 146.3 | 132.4 | 1.11x |
| py_globals | gc_ms_max | 1.72 | 10.8 | 2.40 | 6.28x |
| py_globals | ops_per_s | 261,588.1 | 244,063.3 | 279,584.8 | 0.93x |
| event_widgets runaway | rss_peak_mb | 162.8 | 365.8 | 150.4 | 2.25x |
| event_widgets runaway | gc_ms_max | 114.7 | 149.3 | 132.3 | 1.30x |
| event_widgets runaway | ops_per_s | 23,680.7 | 24,769.7 | 25,232.7 | 1.05x |
