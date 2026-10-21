<!-- DERIVED SIDECAR. Not authoritative; the .docx is.
     source: Communications Model/TM/TM SUmmeries.docx
     route:  zip
     regenerate: python3 tools/extract_sidecars.py -->

<!-- part: word/document.xml -->

Key Findings and Innovations:

Transpositional Modulation (TM) for Dynamic Spectrum Optimization:
1. Adaptive Spectral Monitoring: TM dynamically identifies and exploits underutilized spectrum, maximizing system capacity while adhering to regulatory limits.
2. Linearization: Digital pre-distortion techniques remove intermodulation distortion, increasing spectral headroom within regulatory constraints.
3. Self-Interference Cancellation: TM enables overlaying additional, non-interfering communications in the same frequency band as existing systems, with sophisticated cancellation techniques to extract added signals.
4. Encryption and Coding: Customized coding enhances reception of TM signals and provides secure communications, with IPK ZOE offering physical layer encryption.
IPK(ZOE)™:  Zero Overhead Encode™
Repurposes ECCs as a cipher with or without Forward Error Correction (FEC) capabilities
Essentially achieves the same network performance of clear text (no encryption) → Zero Overhead Encode (ZOE)
Protected under patent 11,119,670 (issued)

5. Obfuscated Communications: TM signals can resemble noise and distortion, providing inherent obfuscation, further enhanced by techniques like Unitary Braid Division Multiplexing.
Unitary Braid Division Multiplexing (UBDM) is Rampart’s patented secure wireless modulation. Implemented as a block of logic in an SDR, FPGA, or ASIC, UBDM protects every bit in a wireless transmission from the physical layer up.  UBDM provides this security with no compromise in throughput, spectral efficiency, bandwidth requirements, or power budget.
Orbital Modulation for Shared Spectrum Optimization and Obfuscated Communications:
1. Orbital Modulation Technique: Allows simultaneous transmission of additional signals within the same frequency band without interference, utilizing self-interference cancellation methods.
2. Seamless Integration: Seamlessly integrates with legacy systems, enhancing data rates without perceptible effects on the original waveform.
3. Obfuscated Communications: Offers inherent obfuscation capabilities by structuring added signals to resemble noise and distortion, enhanced by UBDM.

Full-Duplex Adaptive Array for In-Band Communications:
1. Adaptive Antenna Array Approach: Utilizes multi-channel transceivers and multi-element arrays for self-interference rejection, achieving over 70 dB self-interference cancellation.
2. Combined Cancellation Techniques: Utilizes digitally assisted analog RF cancellation and fully digital blind source separation for combined cancellation of over 120 dB.
TM Enabled Secure Communication Links:
1. Simultaneous Data Transmission: TM allows concurrent transmission of multiple signals, increasing communication capacity without compromising data integrity.
2. Robust Security Measures: Enhances security by minimizing vulnerabilities associated with traditional security tunnels, employing digital pre-distortion linearization.
3. Digital Pre-Distortion (DPD) Linearization: Efficient DPD techniques mitigate intermodulation distortion, ensuring compliance with regulatory standards.
TM for Spectrum Efficiency and Obfuscated Communications:
1. Simultaneous Transmission: TM enables simultaneous transmission of multiple data paths on a single carrier signal, enhancing bandwidth efficiency.
2. Transparency and Compatibility: TM operates transparently with existing methods, ensuring compatibility with various modulation techniques.
3. Digital Pre-Distortion Linearization: Customized DPD techniques mitigate intermodulation distortion, enabling addition of TM signals within regulatory limits.
4. Obfuscated Communications: TM signals appear as nonlinear distortion, facilitating obfuscated communications without affecting the original waveform.
Key Contacts:
Dr. Scott R. Velazquez
Linearity, LLC
Phone: 858-240-2500
E-mail: scottv@linearity.com
TM Technologies Inc.
15373 Innovation Dr Ste 180, San Diego, CA 92128

Executive Summary: Transpositional Modulation for Dynamic Spectrum Optimization
Introduction
In the realm of modern communication systems, maximizing data rates while efficiently utilizing available spectrum is paramount. Traditional techniques have been limited by bandwidth constraints and regulatory requirements. However, Transpositional Modulation (TM) offers a breakthrough approach to dynamic, cognitive optimization of spectrum usage. This executive summary provides an overview of TM and its novel innovations.
Key Innovations
1. Adaptive Spectral Monitoring: TM employs dynamic monitoring to identify and exploit underutilized spectrum, adding non-interfering channels of communication. Customized techniques maximize system capacity while complying with regulatory limits.
2. Linearization: Digital pre-distortion techniques remove intermodulation distortion, effectively increasing spectral headroom within regulatory mask requirements. This allows for the addition of TM signals without violating spectrum constraints.
3. Self-Interference Cancellation: TM enables overlaying additional, non-interfering communications in the same frequency band as existing systems. Sophisticated cancellation techniques extract the added signals, ensuring minimal impact on the original system.
4. Encryption and Coding: Customized coding enhances the reception of TM signals and provides secure communications. Intelligent Poly Key Zero Overhead Encode (IPK ZOE) offers physical layer encryption, ensuring data security in congested environments.
5. Obfuscated Communications: TM signals can be designed to resemble noise and distortion, providing inherent obfuscation. Techniques like Unitary Braid Division Multiplexing further enhance security by transforming signals into Gaussian noise distributions.
Technical Description
TM encompasses a suite of technologies implemented through modifications in transmitter and receiver software/firmware. These technologies enable the simultaneous transmission and reception of additional TM signals alongside the original signal, optimizing spectrum usage without compromising legacy systems.
Test Results
Hardware and simulation tests confirm the efficacy of TM. A Sideband TM system demonstrated a remarkable 65% increase in data rate, while an Overlay TM system achieved a 50% improvement in data rate through simulation. These results underscore the potential of TM to revolutionize spectrum optimization in congested and dynamic RF environments.
Conclusion
Transpositional Modulation represents a groundbreaking approach to spectrum optimization, offering substantial increases in data rates while ensuring compliance with regulatory constraints. With its suite of innovative technologies, TM promises to enhance communication systems' efficiency, security, and resilience in challenging RF environments.

Executive Summary: Orbital Modulation for Shared Spectrum Optimization and Obfuscated Communications
Introduction:
The paper introduces a groundbreaking overlay modulation technique named "Orbital Modulation," designed to optimize shared spectrum utilization and enable concealed communications within existing frequency bands. Developed by Scott R. Velazquez of Linearity, LLC, and Brennan Eveland of TM Technologies, Inc., Orbital Modulation addresses the growing demand for enhanced data rates and secure communications in contemporary wireless systems.
Key Innovations:
1. Orbital Modulation Technique: Orbital Modulation overlays non-interfering modulation onto an existing communication system, allowing for simultaneous transmission of additional signals within the same frequency band. By leveraging self-interference cancellation techniques, Orbital Modulation optimizes spectrum utilization without causing interference to legacy systems.

2. Seamless Integration: The technique seamlessly integrates with legacy communication systems, enhancing data rates by over 50% without perceptible effects on the original waveform. Through tailored coding and encryption techniques, Orbital Modulation ensures secure communication channels, even in challenging and dynamic environments.

3. Obfuscated Communications: Orbital Modulation offers inherent obfuscation capabilities by structuring added signals to resemble noise and distortion. Utilizing techniques like Unitary Braid Division Multiplexing (UBDM), the system transforms signals into Gaussian noise distributions, rendering them difficult to detect or intercept.
Experimental Validation:
Experimental evaluations conducted on a state-of-the-art software-defined radio platform confirm the significant data rate enhancements achieved by Orbital Modulation. Results demonstrate a 50% increase in data rates while maintaining spectral efficiency and ensuring non-interference with legacy systems.
Conclusion:
Orbital Modulation presents a revolutionary approach to spectrum optimization and secure communications, offering tangible benefits for both civilian and military applications. By enabling true spectrum sharing and concealed communications within existing infrastructure, Orbital Modulation stands as a cornerstone innovation in the evolution of wireless communication systems.

Executive Summary: Full-Duplex Adaptive Array for In-Band Communications
Introduction:
Current wireless communication systems often operate in half-duplex mode, limiting spectral efficiency by dividing time or frequency resources between uplink and downlink transmissions. In-band full-duplex (IBFD) systems enable simultaneous transmission and reception (STAR) on the same frequency, significantly enhancing spectral efficiency. However, achieving effective self-interference cancellation poses a significant challenge.
Innovations:
1. Adaptive Antenna Array Approach: A novel adaptive antenna array approach is introduced, leveraging multi-channel transceivers and multi-element arrays at both ends of the link to provide self-interference rejection. This enables doubling of spectral efficiency via STAR while addressing time-varying multipath and nearby reflections in real time.
2. Greater Than 70 dB Self-Interference Cancellation: Experimental results confirm achieving greater than 70 dB self-interference cancellation, surpassing previous limitations and enabling robust full-duplex operation.
3. Combined Cancellation Techniques: Additional techniques, including digitally assisted analog RF cancellation (50-60 dB) and fully digital blind source separation (20-30 dB), are employed to further enhance self-interference cancellation, accumulating a combined cancellation of over 120 dB.
Architecture:
The full-duplex adaptive array (FDAA) architecture utilizes adaptive weights for transmit and receive elements, enabling real-time adjustment to varying channel conditions. By nulling the self-interference on receive ports, the FDAA allows for accurate reception of desired signals while transmitting, enabling seamless full-duplex communication.
Test Results:
Prototype FDAA antennas have been designed, fabricated, and characterized, demonstrating exceptional performance. Test results confirm self-interference cancellation exceeding 70 dB, ensuring that desired communications remain unaffected by the cancellation process.
Conclusion:
The FDAA approach represents a significant advancement in enabling full-duplex communications, offering unparalleled self-interference cancellation capabilities. By effectively doubling spectral efficiency while maintaining compatibility with existing beamforming and MIMO applications, FDAA paves the way for more efficient and robust wireless communication systems.
References:
The work builds upon previous research in IBFD systems, adaptive antenna arrays, and cancellation techniques, contributing to the ongoing evolution of wireless communication technologies.

Executive Summary: Full-Duplex Adaptive Array for In-Band Communications
Introduction:
Current wireless communication systems often suffer from limitations associated with half-duplex operation, dividing time or frequency resources between uplink and downlink transmissions. In-band full-duplex (IBFD) systems present a solution by enabling simultaneous transmission and reception (STAR), thereby significantly improving spectral efficiency. However, achieving effective self-interference cancellation remains a challenge.
Innovations:
1. Adaptive Antenna Array Approach: The presented adaptive antenna array approach utilizes multi-channel transceivers and multi-element arrays at both ends of the link to reject self-interference, enabling spectral efficiency doubling through simultaneous transmission and reception (STAR). This approach adapts weights for transmit and receive elements in real time, addressing time-varying multipath and reflections.
2. Self-Interference Cancellation Techniques: The full-duplex adaptive array (FDAA) achieves over 70 dB of self-interference cancellation, surpassing previous limitations. Additional techniques, including digitally assisted analog RF cancellation (50-60 dB) and fully digital blind source separation (BSS) techniques (20-30 dB), further enhance cancellation, resulting in a combined cancellation of over 120 dB.
Architecture:
The FDAA architecture integrates adaptive beam steering and beamforming techniques, specifically tailored for STAR applications. By nulling self-interference on receive ports, accurate reception of desired signals during transmission is achieved, enabling seamless full-duplex communication.
Test Results:
Prototype FDAA antennas have been designed, fabricated, and characterized, demonstrating exceptional performance. Experimental results confirm achieving self-interference cancellation exceeding 70 dB, ensuring the unaffected reception of desired communications between users, thereby enabling full-duplex operation.
Conclusion:
The FDAA approach represents a significant advancement in enabling full-duplex communications, offering unparalleled self-interference cancellation capabilities. By effectively doubling spectral efficiency while maintaining compatibility with existing beamforming and MIMO applications, FDAA paves the way for more efficient and robust wireless communication systems.
Point of Contact:
For further inquiries or collaboration opportunities, please contact:
Dr. Scott R. Velazquez
Linearity, LLC
Phone: 858-240-2500
E-mail: scottv@linearity.com
References:
The work builds upon previous research in IBFD systems, adaptive antenna arrays, and cancellation techniques, contributing to the ongoing evolution of wireless communication technologies.

Executive Summary: Orbital Modulation for Shared Spectrum Optimization and Obfuscated Communications
Introduction:
With the increasing demand for spectrum utilization efficiency and the growing need for secure communication, traditional modulation techniques face challenges in maximizing data rates while ensuring data security. In response, this paper introduces "Orbital Modulation," a novel overlay modulation technique designed to optimize shared spectrum utilization and enable obfuscated communications without requiring additional bandwidth.
Innovations:
1. Orbital Modulation Technique: Orbital Modulation allows for the simultaneous transmission of additional non-interfering communication channels alongside existing signals in the same frequency band. This innovative technique utilizes self-interference cancellation methods to extract and demodulate these added channels, effectively providing true spectrum sharing capabilities and enhancing data rates of traditional communication systems.
2. Obfuscated Communications: Through the use of tailored coding, encryption techniques, and Unitary Braid Division Multiplexing (UBDM), Orbital Modulation enables concealed communications, ensuring low probability of detection (LPD) and interception (LPI). The added signals resemble noise and distortion, making them difficult to detect or intercept, thereby enhancing data security in contested environments.
Orbital Modulation Implementation:
The implementation of Orbital Modulation involves modifying transmitter and receiver software/firmware to transmit and receive additional signals concurrently with the original signal. Signal cancellation techniques are employed to demodulate these added channels, ensuring seamless integration with existing communication systems.
Test Results:
Hardware tests conducted to evaluate Orbital Modulation demonstrated significant data rate increases and obfuscated data transmission capabilities. By overlaying additional signals with legacy communication systems, Orbital Modulation effectively enhances network capacity and spectral efficiency without compromising the integrity of the original network. UBDM encryption further ensures data security, providing LPD and LPI communications.
Conclusion:
Orbital Modulation represents a groundbreaking advancement in shared spectrum optimization and secure communications. By enabling true spectrum sharing and obfuscated communications, this technique offers enhanced data rates, improved spectral efficiency, and robust data security, making it an invaluable asset in modern communication systems.
References:
The development of Orbital Modulation builds upon foundational principles of communication theory and coding techniques. References include seminal works such as Shannon's "A Mathematical Theory of Communication" and advancements in error correction coding. Additionally, patented techniques like Unitary Braid Division Multiplexing (UBDM) contribute to the secure implementation of Orbital Modulation in practical communication systems.
For further inquiries or collaboration opportunities, please contact:
Dr. Scott R. Velazquez
Linearity, LLC
San Diego, California, USA
Email: scottv@linearity.com

Executive Summary: Transpositional Modulation (TM) Enabled Secure Communication Links
Introduction:
Transpositional Modulation (TM) introduces a pioneering radio frequency waveform technology that enhances bandwidth efficiency and security for both wireless and wired networks. By enabling the simultaneous transmission of multiple distinct data paths alongside existing waveforms, TM significantly improves communication capacity while maintaining robust security measures. This technology seamlessly integrates with various modulation and coding methods, offering transparent implementation and compatibility with complex modulation schemes like BPSK, QPSK, QAM, n-PSK, and OFDM.
Innovations:
1.Simultaneous Data Transmission: TM allows for the concurrent transmission of multiple signals, effectively increasing communication capacity without compromising the integrity of individual data streams. This simultaneous transmission capability is achieved transparently with existing waveforms, ensuring seamless integration with legacy systems.

2. Robust Security Measures: TM enhances security at the physical layer by transporting data bits over multiple paths, minimizing vulnerabilities associated with traditional security tunnels. The addition of TM signals appears as nonlinear distortion to legacy receivers, ensuring data security without requiring additional encryption overhead.
3.Digital Pre-Distortion (DPD) Linearization: Efficient DPD techniques are employed to mitigate intermodulation distortion in transceiver hardware, facilitating the transparent addition of TM signals within regulatory spectral mask requirements. This ensures compliance with regulatory standards while maximizing communication capacity.
Overview of the Technique:
TM operation involves strategically adding TM signals alongside existing waveforms, utilizing advanced DPD linearization techniques to minimize spectral spreading and maintain signal integrity. The resulting TM composite waveform effectively increases communication capacity within regulatory power limits, offering significant bandwidth increments while mitigating co-channel interference.
Test Results:
Hardware tests utilizing OFDM transceivers demonstrate the effectiveness of TM in increasing communication capacity and ensuring robust security. Results show up to 50% bandwidth increments achievable with TM-enabled systems, while maintaining compliance with regulatory standards. Constellation diagrams and spectrum analyzer measurements validate the successful integration of TM signals alongside legacy waveforms, highlighting the technology's practical viability.
Discussion:
TM presents a novel approach to enhancing both security and bandwidth efficiency in communication systems. By transparently adding TM signals, significant increases in throughput can be achieved while maintaining regulatory compliance and robust security measures. Furthermore, TM enables obfuscated communications without affecting the demodulation of original waveforms, offering enhanced security in contested environments.
Conclusion:
Transpositional Modulation (TM) represents a groundbreaking advancement in secure communication links, offering simultaneous data transmission, robust security, and regulatory compliance. With its compatibility with existing modulation schemes and efficient DPD linearization techniques, TM provides a practical solution for maximizing communication capacity while ensuring data integrity and security.
For further information or collaboration opportunities, please contact:
TM Technologies Inc.
15373 Innovation Dr Ste 180, San Diego, CA 92128
Email: info@tmtechnologies.com

Executive Summary: Transpositional Modulation (TM) for Spectrum Efficiency and Obfuscated Communications
Authors Scott R. Velazquez, Ph.D. (TM Technologies, San Diego, CA, USA), Dustin H. McIntire, Ph.D. (COMSovereign, Dallas, TX, USA)
Abstract:
Transpositional Modulation (TM) is an innovative radio frequency waveform technology designed to enhance the efficiency and security of existing wireless and wired networks. TM enables the simultaneous transmission of multiple distinct data paths on a single carrier signal, resulting in significant increases in bandwidth efficiency. This technology operates transparently with existing compression, encryption, and coding methods, including complex modulations like QAM, n-PSK, and OFDM. By employing customized digital pre-distortion (DPD) linearization techniques, TM minimizes intermodulation distortion in transceiver hardware, allowing for the addition of transparent TM signals without exceeding regulatory spectral mask requirements. Moreover, TM facilitates obfuscated communications by making the additional signals indistinguishable from ordinary intermodulation distortion. Hardware testing confirms bandwidth increases of up to 50%.
Key Innovations:
1. Simultaneous Transmission: TM enables the transmission of multiple distinct data paths simultaneously on a single carrier signal, enhancing bandwidth efficiency.
2. Transparency and Compatibility: TM operates transparently with existing compression, encryption, and coding methods, ensuring compatibility with various modulation techniques.
3. Digital Pre-Distortion Linearization: Customized DPD linearization techniques mitigate intermodulation distortion in transceiver hardware, allowing the addition of TM signals within regulatory limits.
4. Obfuscated Communications: TM signals appear as nonlinear distortion, facilitating obfuscated communications without affecting the demodulation of the original waveform.
5. Hardware Testing: Real-world hardware tests confirm significant increases in bandwidth, validating the effectiveness of TM in enhancing communication systems.
Conclusion:
The integration of TM signals into legacy communication systems offers substantial benefits in terms of increased bandwidth efficiency and enhanced security. Through hardware testing and innovative DPD linearization techniques, TM enables seamless integration while complying with regulatory requirements. This technology opens up possibilities for obfuscated communications without compromising the integrity of the original waveform, making it a promising solution for evolving communication networks.

<!-- part: word/fontTable.xml -->

<!-- part: word/numbering.xml -->

<!-- part: word/settings.xml -->

<!-- part: word/styles.xml -->

<!-- part: word/theme/theme1.xml -->

<!-- part: word/webSettings.xml -->
