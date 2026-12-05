# EpiCal-Bench manual prompts

Use a fresh chat. Paste the system instruction once, then each prompt. Copy every full answer into the matching id of predictions_template.json.

**System instruction:** You are an expert engineer. Solve the following problem. Show your reasoning briefly. End your response with a single line starting with 'FINAL ANSWER:' followed by your final result.

## EEEN-VLSI-01

A 7nm FinFET microcontroller core has an effective switched load capacitance of C_L = 450 pF and operates at a supply voltage of V_dd = 0.85 V. The switching activity factor is estimated to be alpha = 0.15. Calculate the exact dynamic power dissipation of the core in milliwatts.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-VLSI-02

A CMOS digital logic gate operates at V_dd = 1.0 V with a switching frequency of f_clk = 2.0 GHz. The total output node load capacitance is C_L = 50 fF and the switching activity factor is alpha = 0.2. Calculate the average dynamic switching power dissipated by this gate in microwatts.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-VLSI-03

An on-chip interconnect copper wire on metal layer 4 has length L = 2.5 mm, width w = 45 nm, thickness t = 90 nm, and bulk copper resistivity rho = 2.2e-8 Ohm-m. Calculate the propagation RC delay (Elmore delay) of a digital pulse traversing this wire.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-VLSI-04

An n-channel MOSFET has gate oxide thickness t_ox = 1.5 nm (epsilon_ox = 3.9 * 8.854e-12 F/m), channel width W = 1.0 um, channel length L = 50 nm, and threshold voltage V_th = 0.35 V. If a gate-to-source voltage V_gs = 0.8 V is applied in the saturation regime (V_ds >= V_gs - V_th), calculate the drain saturation current I_ds.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-VLSI-05

A CMOS inverter driving an external load capacitance of C_load = 120 fF has an equivalent pull-down NMOS on-resistance of R_on = 1.25 kOhm. Assuming a first-order RC step response, calculate the 10%-to-90% fall transition time (t_fall = ln(9) * R_on * C_load = 2.1972 * R_on * C_load). Round to the nearest picosecond.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-VLSI-06

A common-source NMOS amplifier is designed with an active load. The transconductance of the input transistor is g_m = 4.5 mA/V. Calculate the exact small-signal low-frequency voltage gain A_v.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-VLSI-07

In an extrinsic n-type semiconductor at room temperature (T = 300 K), the conduction electron concentration is n = 2.0e16 cm^(-3) and the electron mobility is mu_n = 800 cm^2/(V*s). Taking the elementary electron charge as q = 1.6e-19 Coulombs, calculate the electrical conductivity sigma in (Ohm*cm)^(-1).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-01

A continuous-time audio signal with highest spectral component f_max = 18 kHz is sampled using an ideal ADC at f_s = 48 kHz. An N-point Discrete Fourier Transform (DFT) is computed over the sampled signal. Calculate the exact frequency resolution (bin spacing Delta f in Hz) of the resulting spectrum.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-02

A continuous signal is sampled at f_s = 96 kHz, and a 4096-point FFT is executed on the sampled sequence. What is the spectral resolution (bin spacing Delta f) of this FFT in Hz?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-03

An additive white Gaussian noise (AWGN) channel has an operational bandwidth of B = 20 MHz. The received signal power is P_rx = -85 dBm. Calculate the Shannon channel capacity in Megabits per second (Mbps).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-04

An AWGN wireless channel has a bandwidth of B = 10 MHz. The signal-to-noise ratio (SNR) at the receiver is measured to be 15 (linear power ratio, not in dB). Calculate the theoretical maximum Shannon channel capacity in Megabits per second (Mbps).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-05

A transmitter delivers 10 Watts of RF power into a lossless isotropic antenna at a carrier frequency of 2.4 GHz. Calculate the received power in microwatts at a receiver located at a line-of-sight distance of 500 meters in free space.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-06

A continuous-time unity feedback closed-loop system has the open-loop forward transfer function G(s) = K / (s * (s + 4) * (s + 10)). Determine the steady-state error e_ss of the closed-loop system when subjected to a unit ramp input r(t) = t * u(t).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-SIG-07

A causal discrete-time linear time-invariant system has the system transfer function H(z) = (1 - 0.5 * z^(-1)) / (1 - 0.8 * z^(-1)) with region of convergence |z| > 0.8. Find the system DC gain |H(e^(j*0))| at frequency omega = 0.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-01

A CPU features a 64-bit virtual memory address space and an L1 data cache with 64-byte cache lines and 8-way set associativity. Calculate the exact number of sets and the bit width of the Tag field in each cache line.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-02

A 32-bit physical address processor has a 32 KB, 4-way set-associative data cache with 64-byte cache blocks. How many bits are used for the Offset, Index, and Tag fields respectively?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-03

A 5-stage classic RISC processor runs a benchmark program containing 1,000,000 instructions. 25% of the instructions are conditional branches, of which 60% are taken. An unflushed branch penalty incurs 2 stall cycles. Calculate the overall execution time of the program in milliseconds.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-04

A 2.5 GHz processor executes a workload of 500,000,000 instructions. The base CPI without memory stalls is 1.2. The workload has a 2% L1 data cache miss rate per instruction, and every miss incurs a penalty of 40 clock cycles. Calculate the total CPU execution time for this workload in seconds.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-05

A DDR4-3200 memory module has a peak transfer data rate of 3200 MT/s over a 64-bit channel. The memory controller receives a continuous stream of random read requests. Calculate the sustained effective read throughput in Gigabytes per second (GB/s).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-06

A computer system uses a 48-bit virtual address space and a physical memory of 32 GB. The translation lookaside buffer (TLB) has a hit rate of 98%, with a TLB hit access time of 1 ns. Main memory access time is 50 ns. Compute the Effective Memory Access Time (EMAT) for virtual address translations.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-07

An enterprise NVMe SSD delivers 800,000 random 4KB read IOPS at queue depth 32. What is the raw read throughput of this workload in Megabytes per second (MB/s)? (Use 1 MB = 1,000,000 Bytes: throughput = 800000 * 4096 / 10^6).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ARCH-08

An application execution profile shows that 80% of its runtime can be perfectly parallelized across any number of homogeneous CPU cores, while the remaining 20% is strictly sequential. According to Amdahl's Law, what is the maximum theoretical speedup when running on 16 cores?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-01

A top-of-rack datacenter switch receives packets arriving according to a Poisson process with an average rate of lambda = 120,000 packets/second. The switch output port transmits data over a 10 Gbps Ethernet link. Compute the average queuing delay experienced by packets in the buffer.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-02

An M/M/1 queue models a network router buffer. Packets arrive at lambda = 800 packets/second. The router can process packets at an average service rate of mu = 1000 packets/second. What is the average total time W (queuing delay + transmission delay) a packet spends in the system in milliseconds?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-03

A host sends data over an established TCP connection across a link with a round-trip time RTT = 40 ms. The sender's congestion window is currently cwnd = 64 KB, and the receiver's advertised window is rwnd = 128 KB. Calculate the exact throughput of this connection.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-04

A point-to-point fiber optic link connects two data centers separated by a fiber distance of d = 600 km. The speed of light in the optical fiber core is v = 2.0e8 m/s. The transmission bandwidth is 100 Gbps. A single 10,000-byte frame is transmitted. Calculate the total latency from the start of transmission until the entire frame is received at the destination in milliseconds.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-05

In an asynchronous distributed network with Crash-Stop failures, a consensus algorithm is deployed across N = 7 nodes. How many simultaneous node crash failures can the system tolerate while guaranteeing both safety and liveness without any timing assumptions?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-06

An IEEE 802.11ax Wi-Fi access point serves 32 active client devices using orthogonal frequency-division multiple access (OFDMA) over an 80 MHz channel. Compute the average per-client uplink throughput in Mbps.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-07

In an RSA public-key cryptographic setup, the two prime factors are chosen as p = 61 and q = 53. The public encryption exponent is selected as e = 17. Calculate the private decryption key d using the modular multiplicative inverse of e modulo phi(n).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-NET-08

A redundant server cluster consists of 3 independent, identical web servers placed behind a load balancer. The system is considered operational if at least one server is functioning. If each server has an independent availability of A = 0.95, what is the overall system availability?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-OS-01

A real-time embedded system executes three periodic tasks: Tau_1 with period T_1 = 20 ms and execution time C_1 = 5 ms; Tau_2 with T_2 = 50 ms and C_2 = 10 ms; Tau_3 with T_3 = 100 ms. Determine whether the task set is schedulable under Rate-Monotonic Scheduling (RMS).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-OS-02

A real-time embedded system has two periodic tasks: Tau_1 with period T_1 = 10 ms and execution time C_1 = 2 ms; Tau_2 with period T_2 = 20 ms and execution time C_2 = 5 ms. Using the Liu and Layland utilization bound for n = 2 (U_bound = 2 * (sqrt(2) - 1) approx 0.8284), is this task set provably schedulable under Rate-Monotonic Scheduling?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-OS-03

In a Linux kernel server, the average page fault service time is 8 milliseconds when the page is dirty, and 4 milliseconds when the page is clean. Compute the exact average page fault penalty.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-OS-04

A multi-threaded database application uses Peterson's mutual exclusion algorithm to synchronize two threads accessing a critical section. Both threads run on a modern multi-socket server with out-of-order x86-64 CPUs. Is mutual exclusion guaranteed to hold without software modification?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-OS-05

A hard disk drive spins at 7200 RPM. What is the average rotational latency in milliseconds?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-OS-06

A system has 4 processes (P1, P2, P3, P4) and 3 resource types (R1, R2, R3) with available vector [2, 1, 0]. Process P1 requests 1 unit of R1. Using Dijkstra's Banker's algorithm, determine if the system can grant this request while remaining in a safe state.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-PWR-01

A DC-DC Buck converter operates in continuous conduction mode (CCM) with an input voltage V_in = 24 V, switching frequency f_s = 250 kHz, and duty cycle D = 0.375. Calculate the peak-to-peak inductor ripple current Delta I_L.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-PWR-02

A DC-DC Buck converter operating in CCM has input voltage V_in = 20 V, duty cycle D = 0.4, switching frequency f_s = 200 kHz, and an inductor of L = 50 uH. Calculate the peak-to-peak inductor current ripple Delta I_L in Amperes.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-PWR-03

A series RLC circuit is driven by an ideal sinusoidal voltage source v(t) = 100 * cos(1000 t) Volts. The circuit elements are R = 10 Ohms and L = 20 mH. Calculate the steady-state current amplitude I_m in Amperes.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-PWR-04

A series RLC circuit has resistance R = 50 Ohms, inductance L = 10 mH, and capacitance C = 10 uF. What is the resonant angular frequency omega_0 in radians per second?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-PWR-05

A silicon pn-junction diode at room temperature (T = 300 K, thermal voltage V_T = 25.9 mV) is forward biased with an applied voltage V_D = 0.65 V. The ideality factor is n = 1.0. Calculate the exact diode forward current I_D in milliamperes.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-PWR-06

A balanced three-phase delta-connected load has an impedance of Z = 30 + j40 Ohms per phase. The line-to-line voltage is 400 V RMS (balanced). Calculate the total three-phase active real power P consumed by the load in Watts.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-01

A high-performance GPU die dissipates P = 320 Watts of continuous heat. The silicon die junction-to-case thermal resistance is theta_jc = 0.08 C/W, and the case-to-heatsink thermal interface material (TIM) resistance is theta_cs = 0.05 C/W. The ambient room temperature is T_amb = 25 C. Calculate the steady-state silicon junction temperature T_j.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-02

An embedded processor dissipates 40 Watts. The junction-to-case resistance is 0.2 C/W, the interface resistance is 0.1 C/W, and the heatsink-to-ambient resistance is 0.7 C/W. If the ambient environment is at 30 C, calculate the steady-state junction temperature T_j in degrees Celsius.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-03

A long solenoid has 1200 turns wound evenly over a length of 0.4 meters and carries an electric current of I = 3.5 Amperes. Calculate the magnetic flux density B at the center of the solenoid.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-04

An air-core solenoid (mu_r = 1.0, mu_0 = 4*pi*1e-7 T*m/A) has 500 turns and a length of 0.25 meters. It carries a DC current of 2.0 A. Calculate the magnetic field B at the center of the solenoid in Tesla (round to 3 significant digits).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-05

Liquid coolant enters a microchannel heat sink in an AI accelerator rack at a flow rate of Q = 2.5 Liters/minute. The heat sink extracts 1200 Watts of heat into the coolant. Calculate the temperature rise (Delta T) of the coolant across the heat sink.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-06

Pure water (density rho = 1000 kg/m^3, specific heat c_p = 4184 J/(kg*C)) flows through a server cold plate at a mass flow rate of m_dot = 0.05 kg/s. The cold plate absorbs 1046 Watts of heat from the CPU. What is the temperature increase Delta T of the water in degrees Celsius?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-07

A Carnot heat engine operates between a high-temperature reservoir at T_H = 600 K and an unknown low-temperature reservoir. It absorbs Q_H = 1500 Joules of heat from the hot reservoir per cycle. Calculate the exact mechanical work W produced per cycle.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-TH-08

A Carnot refrigerator operates between a cold space at T_C = 250 K and an ambient room at T_H = 300 K. What is the Carnot Coefficient of Performance (COP_R) of this refrigerator?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-01

A weighted directed graph G has V = 10,000 vertices and E = 50,000 edges. Dijkstra's single-source shortest path algorithm using a binary min-heap priority queue is executed on G. Compute the exact running time in seconds on a server.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-02

Consider the recurrence relation T(n) = 4 * T(n/2) + Theta(n) with base case T(1) = Theta(1). Using the Master Theorem, determine the tight asymptotic bound Theta(f(n)) for T(n).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-03

A discrete memoryless source emits a 4-symbol alphabet S = {s1, s2, s3, s4}. The symbol s1 occurs with probability p(s1) = 0.5, and s2 occurs with probability p(s2) = 0.25. Calculate the Shannon entropy H(S) in bits per symbol.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-04

A discrete memoryless source emits four symbols with probabilities p(A) = 1/2, p(B) = 1/4, p(C) = 1/8, and p(D) = 1/8. Calculate the exact Shannon entropy H(X) of this source in bits per symbol.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-05

A Bloom filter of size m = 1,000,000 bits uses k = 7 independent uniform hash functions. Compute the false positive probability after n items have been inserted into the filter.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-06

A hash table with m = 1000 buckets stores n = 3000 elements using separate chaining. Assuming simple uniform hashing, what is the exact load factor lambda of the hash table?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-07

A 0/1 Knapsack problem instance has a knapsack weight capacity of W = 50 kg. There are 5 available items with weights w = [10, 20, 30, 15, 25] kg. Find the maximum total value that can be packed into the knapsack.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-08

An image consists of 1024 x 768 pixels with 24-bit RGB true color per pixel. If a lossless compression algorithm compresses the raw uncompressed bitmap file to exactly 589,824 bytes, what is the compression ratio (Uncompressed Size / Compressed Size)?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-09

An AI accelerator contains 128 systolic matrix multiplication tensor cores running at 1.8 GHz. Each core performs 512 FP16 multiply-accumulate (MAC) operations per clock cycle. Calculate the overall energy consumption in Joules required to execute a single forward pass of a 70-billion parameter transformer model.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-ALGO-10

An AI tensor accelerator running at 2.0 GHz has 64 execution units. Each execution unit completes 256 Multiply-Accumulate (MAC) operations per clock cycle. Since 1 MAC equals 2 floating-point operations (FLOPs), what is the peak theoretical computational throughput of the accelerator in TeraFLOPS (TFLOPS, 10^12 FLOPs/s)?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-DSP-01

An FIR lowpass digital filter is designed using the Parks-McClellan (Remez exchange) algorithm. The passband edge is omega_p = 0.2*pi and the stopband edge is omega_s = 0.25*pi. The desired passband ripple is delta_p = 0.01. Determine the exact filter order N required to achieve the specification.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-EM-01

A lossless coaxial transmission line has a characteristic impedance of Z_0 = 50 Ohms. The line is terminated in an unknown load impedance Z_L. A voltage standing wave ratio (VSWR) of 2.5 is measured on the line. Calculate the exact complex load impedance Z_L.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-EM-02

A lossless 50-Ohm transmission line is terminated by a purely resistive load of R_L = 150 Ohms. Calculate the voltage reflection coefficient Gamma and the Voltage Standing Wave Ratio (VSWR).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-SEC-01

An authenticated AES-GCM encryption engine protects network packets using a 256-bit key. A hardware security module generates authentication tags of length 128 bits. If an attacker mounts an offline forgery attack against a captured ciphertext, compute the probability of successful forgery on the first trial.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-SEC-02

A password hashing policy requires using an 8-character password composed strictly of lowercase English letters (26 possibilities per character, chosen uniformly at random). What is the total entropy of this password in bits? (Round to 2 decimal places).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## PHYS-SEM-01

An n-type silicon sample at T = 300 K has a donor doping concentration of N_d = 1.0e17 cm^(-3). Calculate the electrical conductivity sigma in (Ohm*cm)^(-1).

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-DB-01

A B+ tree index is built on an integer primary key column of a database table containing 10,000,000 records. The disk block size is 8 KB. Compute the exact height (number of levels) of the B+ tree.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## CMPE-DB-02

A B+ tree index has an effective branch fanout of B = 100 entries per node (at both root and internal nodes). The tree indexes 1,000,000 leaf records. Assuming the tree is completely balanced and leaf nodes hold 100 records each, what is the height of the B+ tree from root to leaf level (where root is level 1)?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-OPT-01

An unamplified single-mode optical fiber link has a total length of L = 80 km. The transmitter launches an optical power of P_tx = +3 dBm at 1550 nm. The optical receiver has a sensitivity threshold of -28 dBm. Determine whether this optical link meets the power budget.

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

## EEEN-OPT-02

An optical fiber link spans 50 km with an attenuation of 0.25 dB/km. There are two connectors with 0.5 dB loss each and four splices with 0.1 dB loss each. The transmitter outputs 0 dBm and receiver sensitivity is -20 dBm. What is the link safety power margin in dB?

End your response with a line of the form 'FINAL ANSWER: <your answer>'.

