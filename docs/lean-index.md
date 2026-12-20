# Public Lean declarations

[Theorem map](theorem-map.md) · [Audit commands](../lean/Audit.lean) · [Proof entry point](../lean/Solution.lean)

The 22 comparisons appear first. The following 431 declarations are additional checks of axiom dependencies and kernel replay. The groups locate a proof step in the paper. Select a name to read its full Lean type, hypotheses and proof. Several steps supply related estimates for a different proof of the same final statement.

## Solution

| Statement | Declaration and proof |
| --- | --- |
| Theorem 1.1. Conditional and unconditional bounds throughout both ranges | [`CirculantClaim.conditional_bound`](../lean/Solution.lean#L66) |
| Theorem 1.2. A single matrix with both lower bounds | [`CirculantClaim.matrix_exists`](../lean/Solution.lean#L76) |
| Theorem 1.2. Average over the first row | [`CirculantClaim.matrix_average`](../lean/Solution.lean#L84) |
| Equation (1.1). Change of summation index from the matrix product | [`CirculantClaim.correlation`](../lean/Solution.lean#L117) |
| Section 8. Entropy of a uniform string | [`CirculantClaim.entropy_bits`](../lean/Solution.lean#L122) |
| Section 8. Entropy of a nonempty prefix of the random circulant | [`CirculantClaim.entropy_matrix`](../lean/Solution.lean#L125) |
| Sections 1 and 8. Real and integer products have the same entropy | [`CirculantClaim.real_agrees`](../lean/Solution.lean#L129) |
| Section 1. The prescribed number of rows is less than n precisely from n = 22027 | [`CirculantClaim.cutoff`](../lean/Solution.lean#L133) |
| Section 8. The unused existential in the catalogue is equivalent to no size threshold beyond two | [`CirculantClaim.catalogue_iff_all`](../lean/Solution.lean#L136) |
| Section 8. Unconditional entropy for all n at least two in the catalogue convention | [`CirculantClaim.catalogue_solution`](../lean/Solution.lean#L140) |
| Section 8. An answer to the catalogue suffices for the eventual real-product assertion | [`CirculantClaim.original_of_catalogue`](../lean/Solution.lean#L143) |
| MathOverflow 176987. Eventual bound with 0 &lt; s &lt; n, first rows and real products | [`CirculantClaim.original`](../lean/Solution.lean#L146) |
| MathOverflow 176987. The real-product assertion for every n at least 22027 | [`CirculantClaim.real_bound`](../lean/Solution.lean#L149) |
| Section 2. Conditional entropy for log n at most 99 | [`CirculantClaim.parity_range`](../lean/Solution.lean#L155) |
| Section 2. Conditional entropy for 99 &lt; log n ≤ 250 | [`CirculantClaim.middle_range`](../lean/Solution.lean#L160) |
| Equation (1.4). Shared-input pair count after clearing the normalization | [`CirculantClaim.collisions`](../lean/Solution.lean#L165) |
| Section 7. Matrix bound for every natural height, with zero width at heights zero and one | [`CirculantClaim.all_heights`](../lean/Solution.lean#L171) |
| Clifford, Jalsenius and Sach, Conjecture 1. One pair of positive constants for every positive height | [`CirculantClaim.cjs`](../lean/Solution.lean#L177) |
| Section 7. Exact width at a power of two | [`CirculantClaim.width_pow`](../lean/Solution.lean#L183) |
| Section 7. A Toeplitz matrix of height 2^e and width e times 2^e | [`CirculantClaim.power_matrix`](../lean/Solution.lean#L186) |
| Corollary 7.1, Step 1. One binary vector realizing high-entropy blocks at all prescribed separated scales | [`CirculantClaim.simultaneous`](../lean/Solution.lean#L192) |
| Section 8. Conditional entropy 11/8 bits and shared-input collision probability 15/32 | [`CirculantClaim.two_bits`](../lean/Solution.lean#L203) |

## CirculantEntropy.Binary

| Proof step | Lean declarations |
| --- | --- |
| Section 2, kernel of the binary projection | [`circShiftIdx_eq_sub`](../lean/CirculantEntropy/Binary.lean#L18) · [`circKernel_card_le`](../lean/CirculantEntropy/Binary.lean#L28) |
| Section 2, information and fibre inequalities | [`fibre_le_of_eq_imp`](../lean/CirculantEntropy/Binary.lean#L129) · [`fibre_le_comp`](../lean/CirculantEntropy/Binary.lean#L137) · [`entropy_eq_average_information`](../lean/CirculantEntropy/Binary.lean#L146) · [`entropy_le_of_fibre_le`](../lean/CirculantEntropy/Binary.lean#L170) · [`entropy_comp_le`](../lean/CirculantEntropy/Binary.lean#L185) · [`entropy_ge_of_fibre_le_real`](../lean/CirculantEntropy/Binary.lean#L191) · [`le_entropy_of_rpow_mul_fibre_le`](../lean/CirculantEntropy/Binary.lean#L205) · [`le_entropy_of_pow_mul_fibre_le`](../lean/CirculantEntropy/Binary.lean#L219) · [`le_entropy_of_pow_mul_comp_fibre_le`](../lean/CirculantEntropy/Binary.lean#L227) |
| Section 2, expansion over binary characters | [`fibre_binaryMatrix_mul_pow_eq`](../lean/CirculantEntropy/Binary.lean#L286) · [`fibre_binaryMatrix_mul_pow_le`](../lean/CirculantEntropy/Binary.lean#L340) |
| Section 2, projection of fibres and prefix entropy | [`injective_bit`](../lean/CirculantEntropy/Binary.lean#L382) · [`fibres_project`](../lean/CirculantEntropy/Binary.lean#L390) · [`scaled_fibre_le`](../lean/CirculantEntropy/Binary.lean#L402) · [`output_fibre_bound`](../lean/CirculantEntropy/Binary.lean#L415) · [`entropy_prefix`](../lean/CirculantEntropy/Binary.lean#L423) · [`entropy_log_le_99`](../lean/CirculantEntropy/Binary.lean#L443) |
| Section 1, splitting the catalogue proof at log n = 99 | [`close`](../lean/CirculantEntropy/Binary.lean#L495) |

## CirculantEntropy.ConditionalEntropy

| Proof step | Lean declarations |
| --- | --- |
| Section 1, collision entropy and change of variables | [`collision_entropy`](../lean/CirculantEntropy/ConditionalEntropy.lean#L32) · [`change_input`](../lean/CirculantEntropy/ConditionalEntropy.lean#L68) |
| Section 1, reversal and interchange of the two inputs | [`shift_val`](../lean/CirculantEntropy/ConditionalEntropy.lean#L82) · [`reflect_twice`](../lean/CirculantEntropy/ConditionalEntropy.lean#L92) · [`swapped`](../lean/CirculantEntropy/ConditionalEntropy.lean#L111) · [`interchange`](../lean/CirculantEntropy/ConditionalEntropy.lean#L122) |
| Section 2, parity and short prefixes | [`sub_inj`](../lean/CirculantEntropy/ConditionalEntropy.lean#L144) · [`pair_slice`](../lean/CirculantEntropy/ConditionalEntropy.lean#L153) · [`par_bound`](../lean/CirculantEntropy/ConditionalEntropy.lean#L176) · [`via_prefix`](../lean/CirculantEntropy/ConditionalEntropy.lean#L183) · [`two`](../lean/CirculantEntropy/ConditionalEntropy.lean#L198) · [`small`](../lean/CirculantEntropy/ConditionalEntropy.lean#L209) |
| Section 2, intermediate range of the conditional estimate | [`medium`](../lean/CirculantEntropy/ConditionalEntropy.lean#L249) |
| Section 6, choice of the projection dimension and constants | [`log_loss`](../lean/CirculantEntropy/ConditionalEntropy.lean#L300) · [`pick_size`](../lean/CirculantEntropy/ConditionalEntropy.lean#L311) · [`numeric`](../lean/CirculantEntropy/ConditionalEntropy.lean#L348) |
| Equation (1.4) and Theorem 1.1 | [`fewer_collisions`](../lean/CirculantEntropy/ConditionalEntropy.lean#L381) · [`fewer_rows`](../lean/CirculantEntropy/ConditionalEntropy.lean#L405) · [`all_n`](../lean/CirculantEntropy/ConditionalEntropy.lean#L416) |

## CirculantEntropy.Entropy

| Proof step | Lean declarations |
| --- | --- |
| Section 2, binary range | [`small`](../lean/CirculantEntropy/Entropy.lean#L13) |
| Section 1, finite entropy and collisions | [`fibpos`](../lean/CirculantEntropy/Entropy.lean#L17) · [`sum_fib`](../lean/CirculantEntropy/Entropy.lean#L21) · [`fib_prod`](../lean/CirculantEntropy/Entropy.lean#L28) · [`info_sum`](../lean/CirculantEntropy/Entropy.lean#L36) · [`conditioned`](../lean/CirculantEntropy/Entropy.lean#L65) · [`pairs_entropy`](../lean/CirculantEntropy/Entropy.lean#L91) · [`sizeBits`](../lean/CirculantEntropy/Entropy.lean#L129) · [`reducePairs`](../lean/CirculantEntropy/Entropy.lean#L131) |
| Section 2, discrete Fourier inversion and the moment of order 22 | [`chi_sum`](../lean/CirculantEntropy/Entropy.lean#L145) · [`chi_orth`](../lean/CirculantEntropy/Entropy.lean#L152) · [`chi_orth_pi`](../lean/CirculantEntropy/Entropy.lean#L157) · [`fac_nonneg`](../lean/CirculantEntropy/Entropy.lean#L169) · [`fac_le`](../lean/CirculantEntropy/Entropy.lean#L170) · [`fac_pow`](../lean/CirculantEntropy/Entropy.lean#L174) · [`fac_moment`](../lean/CirculantEntropy/Entropy.lean#L190) · [`charcol_sum`](../lean/CirculantEntropy/Entropy.lean#L211) · [`fibre_fourier`](../lean/CirculantEntropy/Entropy.lean#L233) |
| Section 2, products over blocks and the atom bound | [`hc`](../lean/CirculantEntropy/Entropy.lean#L253) · [`unon`](../lean/CirculantEntropy/Entropy.lean#L254) · [`ule`](../lean/CirculantEntropy/Entropy.lean#L255) · [`umoment`](../lean/CirculantEntropy/Entropy.lean#L256) · [`amgm22`](../lean/CirculantEntropy/Entropy.lean#L259) · [`block_bound`](../lean/CirculantEntropy/Entropy.lean#L272) · [`block_sum`](../lean/CirculantEntropy/Entropy.lean#L280) · [`atom_bound`](../lean/CirculantEntropy/Entropy.lean#L294) · [`c_le`](../lean/CirculantEntropy/Entropy.lean#L312) · [`fac_entropy`](../lean/CirculantEntropy/Entropy.lean#L319) |
| Section 2, passage from binary rank to injectivity modulo sixteen | [`lift8_add`](../lean/CirculantEntropy/Entropy.lean#L348) · [`lift8_bit`](../lean/CirculantEntropy/Entropy.lean#L349) · [`lift8_inj`](../lean/CirculantEntropy/Entropy.lean#L351) · [`lift8_sum`](../lean/CirculantEntropy/Entropy.lean#L352) · [`mod2_to_16`](../lean/CirculantEntropy/Entropy.lean#L359) |
| Section 2, rank and location of the good blocks | [`blockKernel`](../lean/CirculantEntropy/Entropy.lean#L396) · [`start_end`](../lean/CirculantEntropy/Entropy.lean#L493) · [`block_inj`](../lean/CirculantEntropy/Entropy.lean#L505) · [`good_blocks`](../lean/CirculantEntropy/Entropy.lean#L520) |
| Section 2, conditional averaging and the second finite range | [`comm_entropy`](../lean/CirculantEntropy/Entropy.lean#L563) · [`nonneg_entropy`](../lean/CirculantEntropy/Entropy.lean#L577) · [`good_entropy`](../lean/CirculantEntropy/Entropy.lean#L583) · [`medium`](../lean/CirculantEntropy/Entropy.lean#L600) · [`through250`](../lean/CirculantEntropy/Entropy.lean#L646) |
| Section 6, dimensions and the large range of the unconditional estimate | [`finish`](../lean/CirculantEntropy/Entropy.lean#L652) · [`log_little`](../lean/CirculantEntropy/Entropy.lean#L666) · [`choose_m`](../lean/CirculantEntropy/Entropy.lean#L675) · [`numerical`](../lean/CirculantEntropy/Entropy.lean#L712) · [`large_n`](../lean/CirculantEntropy/Entropy.lean#L742) |
| Section 8, stronger unconditional catalogue result | [`solution`](../lean/CirculantEntropy/Entropy.lean#L760) · [`entropy_all_n`](../lean/CirculantEntropy/Entropy.lean#L764) |

## CirculantEntropy.EntropyTheorems

| Proof step | Lean declarations |
| --- | --- |
| Theorem 1.1, prefixes and both ranges | [`monotone`](../lean/CirculantEntropy/EntropyTheorems.lean#L26) · [`correlations`](../lean/CirculantEntropy/EntropyTheorems.lean#L42) |
| Theorem 1.2, matrix with both lower bounds | [`toeplitz`](../lean/CirculantEntropy/EntropyTheorems.lean#L54) |

## CirculantEntropy.Exceptional

| Proof step | Lean declarations |
| --- | --- |
| Section 5, arithmetic of the power basis | [`vec_val`](../lean/CirculantEntropy/Exceptional.lean#L43) · [`vec_inj`](../lean/CirculantEntropy/Exceptional.lean#L45) · [`finrank`](../lean/CirculantEntropy/Exceptional.lean#L48) · [`vec_pow`](../lean/CirculantEntropy/Exceptional.lean#L51) · [`ev_pow`](../lean/CirculantEntropy/Exceptional.lean#L56) · [`ev_unit`](../lean/CirculantEntropy/Exceptional.lean#L59) · [`ev_power`](../lean/CirculantEntropy/Exceptional.lean#L63) · [`vec_one`](../lean/CirculantEntropy/Exceptional.lean#L77) · [`vec_prod_pow`](../lean/CirculantEntropy/Exceptional.lean#L83) · [`extend`](../lean/CirculantEntropy/Exceptional.lean#L90) · [`vec_prod`](../lean/CirculantEntropy/Exceptional.lean#L100) · [`vec_nat`](../lean/CirculantEntropy/Exceptional.lean#L107) · [`regular`](../lean/CirculantEntropy/Exceptional.lean#L111) |
| Section 5, denominators and their translates | [`den_iff`](../lean/CirculantEntropy/Exceptional.lean#L134) · [`class_bound`](../lean/CirculantEntropy/Exceptional.lean#L137) · [`den_sub_vec`](../lean/CirculantEntropy/Exceptional.lean#L159) · [`weight_nn`](../lean/CirculantEntropy/Exceptional.lean#L168) · [`small_sum`](../lean/CirculantEntropy/Exceptional.lean#L169) · [`rem_mem`](../lean/CirculantEntropy/Exceptional.lean#L206) · [`den_rem`](../lean/CirculantEntropy/Exceptional.lean#L212) |
| Section 5, summation of the continuous majorant | [`major_ct`](../lean/CirculantEntropy/Exceptional.lean#L217) · [`major_nn`](../lean/CirculantEntropy/Exceptional.lean#L220) · [`local_sum`](../lean/CirculantEntropy/Exceptional.lean#L224) · [`all_sum`](../lean/CirculantEntropy/Exceptional.lean#L250) · [`dominates`](../lean/CirculantEntropy/Exceptional.lean#L267) |
| Section 5, coordinates and invariance under the signed shift | [`z_isometry`](../lean/CirculantEntropy/Exceptional.lean#L276) · [`rot0_pair`](../lean/CirculantEntropy/Exceptional.lean#L298) · [`rot0_norm`](../lean/CirculantEntropy/Exceptional.lean#L305) · [`rot_power`](../lean/CirculantEntropy/Exceptional.lean#L322) · [`rot_period`](../lean/CirculantEntropy/Exceptional.lean#L333) · [`vec_decode`](../lean/CirculantEntropy/Exceptional.lean#L342) · [`lat_pair`](../lean/CirculantEntropy/Exceptional.lean#L345) · [`rot_preserves`](../lean/CirculantEntropy/Exceptional.lean#L350) |
| Section 5, invariant sections and the graph of a slope | [`vec_sum`](../lean/CirculantEntropy/Exceptional.lean#L374) · [`inside_sub`](../lean/CirculantEntropy/Exceptional.lean#L383) · [`inside_sum`](../lean/CirculantEntropy/Exceptional.lean#L388) · [`line_span`](../lean/CirculantEntropy/Exceptional.lean#L394) · [`vert`](../lean/CirculantEntropy/Exceptional.lean#L412) · [`no_vertical`](../lean/CirculantEntropy/Exceptional.lean#L420) · [`graph`](../lean/CirculantEntropy/Exceptional.lean#L439) |
| Section 5, large mass and the integral over the cube | [`large`](../lean/CirculantEntropy/Exceptional.lean#L478) · [`exceptional`](../lean/CirculantEntropy/Exceptional.lean#L515) |

## CirculantEntropy.Fourier

| Proof step | Lean declarations |
| --- | --- |
| Section 3, characters, periodic Gaussian and summability | [`chi_cont`](../lean/CirculantEntropy/Fourier.lean#L16) · [`chi_zero`](../lean/CirculantEntropy/Fourier.lean#L17) · [`chi_norm`](../lean/CirculantEntropy/Fourier.lean#L18) · [`chi_add`](../lean/CirculantEntropy/Fourier.lean#L19) · [`chi_neg`](../lean/CirculantEntropy/Fourier.lean#L21) · [`chi_sub`](../lean/CirculantEntropy/Fourier.lean#L24) · [`g_pos`](../lean/CirculantEntropy/Fourier.lean#L26) · [`g_sum`](../lean/CirculantEntropy/Fourier.lean#L27) · [`win_nn`](../lean/CirculantEntropy/Fourier.lean#L39) · [`phase_sum`](../lean/CirculantEntropy/Fourier.lean#L40) · [`one_dim`](../lean/CirculantEntropy/Fourier.lean#L46) · [`chi_sum`](../lean/CirculantEntropy/Fourier.lean#L71) · [`lump_nn`](../lean/CirculantEntropy/Fourier.lean#L78) · [`lump_sum`](../lean/CirculantEntropy/Fourier.lean#L79) · [`dot_sub`](../lean/CirculantEntropy/Fourier.lean#L86) · [`dot_add`](../lean/CirculantEntropy/Fourier.lean#L88) · [`rho_pos`](../lean/CirculantEntropy/Fourier.lean#L91) |
| Section 3, Gaussian Fourier expansion and the block sum | [`poisson`](../lean/CirculantEntropy/Fourier.lean#L93) · [`mass_sum`](../lean/CirculantEntropy/Fourier.lean#L106) · [`amp_sq`](../lean/CirculantEntropy/Fourier.lean#L119) · [`osc_sum`](../lean/CirculantEntropy/Fourier.lean#L131) · [`osc_upper`](../lean/CirculantEntropy/Fourier.lean#L143) |
| Section 3, pairs of box points with prescribed difference | [`mem_box`](../lean/CirculantEntropy/Fourier.lean#L159) · [`box_card`](../lean/CirculantEntropy/Fourier.lean#L161) · [`diff_card`](../lean/CirculantEntropy/Fourier.lean#L164) · [`one_card`](../lean/CirculantEntropy/Fourier.lean#L182) · [`diff_upper`](../lean/CirculantEntropy/Fourier.lean#L195) · [`pair_expansion`](../lean/CirculantEntropy/Fourier.lean#L200) |
| Section 3, uniform estimate for one group | [`collision`](../lean/CirculantEntropy/Fourier.lean#L221) · [`centre_rho`](../lean/CirculantEntropy/Fourier.lean#L238) · [`base_bound`](../lean/CirculantEntropy/Fourier.lean#L252) · [`num_bound`](../lean/CirculantEntropy/Fourier.lean#L274) · [`group_bound`](../lean/CirculantEntropy/Fourier.lean#L285) |
| Section 3, torus orthogonality and projection | [`one_orth`](../lean/CirculantEntropy/Fourier.lean#L298) · [`orth`](../lean/CirculantEntropy/Fourier.lean#L312) · [`dot_diff`](../lean/CirculantEntropy/Fourier.lean#L323) · [`chi_integrable`](../lean/CirculantEntropy/Fourier.lean#L325) · [`orth_re`](../lean/CirculantEntropy/Fourier.lean#L328) · [`full_energy`](../lean/CirculantEntropy/Fourier.lean#L335) · [`project`](../lean/CirculantEntropy/Fourier.lean#L345) |
| Section 3, independent bits and the six-bit encoding | [`piece_ct`](../lean/CirculantEntropy/Fourier.lean#L363) · [`piece_nn`](../lean/CirculantEntropy/Fourier.lean#L364) · [`piece_le`](../lean/CirculantEntropy/Fourier.lean#L365) · [`factor`](../lean/CirculantEntropy/Fourier.lean#L372) · [`code_eq`](../lean/CirculantEntropy/Fourier.lean#L383) · [`code_range`](../lean/CirculantEntropy/Fourier.lean#L388) · [`code_inj`](../lean/CirculantEntropy/Fourier.lean#L396) · [`encode_val`](../lean/CirculantEntropy/Fourier.lean#L416) · [`encode_inj`](../lean/CirculantEntropy/Fourier.lean#L420) · [`wd_card`](../lean/CirculantEntropy/Fourier.lean#L424) · [`cover`](../lean/CirculantEntropy/Fourier.lean#L426) |
| Section 3, averaging a group of bits | [`block_bound`](../lean/CirculantEntropy/Fourier.lean#L433) · [`patch_hit`](../lean/CirculantEntropy/Fourier.lean#L461) · [`patch_sum`](../lean/CirculantEntropy/Fourier.lean#L466) · [`patch_diff`](../lean/CirculantEntropy/Fourier.lean#L484) · [`patch_lin`](../lean/CirculantEntropy/Fourier.lean#L495) · [`contract`](../lean/CirculantEntropy/Fourier.lean#L504) |
| Section 3, iteration over the disjoint groups | [`cross_eq`](../lean/CirculantEntropy/Fourier.lean#L543) · [`once`](../lean/CirculantEntropy/Fourier.lean#L562) · [`contraction_le`](../lean/CirculantEntropy/Fourier.lean#L577) · [`many`](../lean/CirculantEntropy/Fourier.lean#L584) |
| Section 3, injective choices of input indices | [`idx_window`](../lean/CirculantEntropy/Fourier.lean#L619) · [`idx_lt`](../lean/CirculantEntropy/Fourier.lean#L624) · [`window_eq`](../lean/CirculantEntropy/Fourier.lean#L628) · [`idx_inj`](../lean/CirculantEntropy/Fourier.lean#L635) · [`shift_eq`](../lean/CirculantEntropy/Fourier.lean#L643) · [`orig_lt`](../lean/CirculantEntropy/Fourier.lean#L654) · [`xo_lt`](../lean/CirculantEntropy/Fourier.lean#L662) · [`vo_lt`](../lean/CirculantEntropy/Fourier.lean#L666) · [`xo_inj`](../lean/CirculantEntropy/Fourier.lean#L672) · [`vo_inj`](../lean/CirculantEntropy/Fourier.lean#L684) · [`X_inj`](../lean/CirculantEntropy/Fourier.lean#L703) · [`Vp_inj`](../lean/CirculantEntropy/Fourier.lean#L714) |
| Section 3, within-group and cross-group coefficients | [`offset`](../lean/CirculantEntropy/Fourier.lean#L723) · [`w_ct`](../lean/CirculantEntropy/Fourier.lean#L739) · [`w_same`](../lean/CirculantEntropy/Fourier.lean#L747) · [`w_later`](../lean/CirculantEntropy/Fourier.lean#L766) · [`good`](../lean/CirculantEntropy/Fourier.lean#L784) |
| Sections 3 and 5, average of the projection energy | [`contraction_ct`](../lean/CirculantEntropy/Fourier.lean#L789) · [`averaged`](../lean/CirculantEntropy/Fourier.lean#L800) · [`proj_eq`](../lean/CirculantEntropy/Fourier.lean#L808) · [`proj_dot`](../lean/CirculantEntropy/Fourier.lean#L816) · [`proj_energy`](../lean/CirculantEntropy/Fourier.lean#L847) · [`proj_integrable`](../lean/CirculantEntropy/Fourier.lean#L853) |
| Equation (1.4), projection bound before numerical specialization | [`pair_bound`](../lean/CirculantEntropy/Fourier.lean#L864) |

## CirculantEntropy.Gaussian

| Proof step | Lean declarations |
| --- | --- |
| Section 4, trace and Gaussian weights | [`trace_basis`](../lean/CirculantEntropy/Gaussian.lean#L37) · [`trace_cont`](../lean/CirculantEntropy/Gaussian.lean#L40) · [`tr`](../lean/CirculantEntropy/Gaussian.lean#L50) · [`nice_closed`](../lean/CirculantEntropy/Gaussian.lean#L52) · [`cs`](../lean/CirculantEntropy/Gaussian.lean#L65) · [`norm`](../lean/CirculantEntropy/Gaussian.lean#L84) · [`quad_le`](../lean/CirculantEntropy/Gaussian.lean#L96) · [`wt_nn`](../lean/CirculantEntropy/Gaussian.lean#L104) · [`wt_le`](../lean/CirculantEntropy/Gaussian.lean#L106) · [`wt_one`](../lean/CirculantEntropy/Gaussian.lean#L109) · [`wt_eq`](../lean/CirculantEntropy/Gaussian.lean#L111) · [`wt0`](../lean/CirculantEntropy/Gaussian.lean#L124) |
| Section 4, semicontinuity and the maximum | [`repr`](../lean/CirculantEntropy/Gaussian.lean#L126) · [`wt_shift`](../lean/CirculantEntropy/Gaussian.lean#L141) · [`term_semict`](../lean/CirculantEntropy/Gaussian.lean#L157) · [`pointing`](../lean/CirculantEntropy/Gaussian.lean#L172) · [`term_le`](../lean/CirculantEntropy/Gaussian.lean#L180) · [`term_nn`](../lean/CirculantEntropy/Gaussian.lean#L189) · [`score_eq`](../lean/CirculantEntropy/Gaussian.lean#L198) · [`coarse`](../lean/CirculantEntropy/Gaussian.lean#L201) · [`sum`](../lean/CirculantEntropy/Gaussian.lean#L206) · [`wt`](../lean/CirculantEntropy/Gaussian.lean#L209) · [`pos`](../lean/CirculantEntropy/Gaussian.lean#L213) · [`score_upper`](../lean/CirculantEntropy/Gaussian.lean#L218) · [`score_max`](../lean/CirculantEntropy/Gaussian.lean#L254) |
| Section 4, tilted Gaussian sums | [`light_nn`](../lean/CirculantEntropy/Gaussian.lean#L284) · [`tilt_nn`](../lean/CirculantEntropy/Gaussian.lean#L287) · [`light_sq`](../lean/CirculantEntropy/Gaussian.lean#L290) · [`moment_zero`](../lean/CirculantEntropy/Gaussian.lean#L293) · [`light_bound`](../lean/CirculantEntropy/Gaussian.lean#L295) · [`light`](../lean/CirculantEntropy/Gaussian.lean#L311) · [`tilt`](../lean/CirculantEntropy/Gaussian.lean#L316) · [`zero_out`](../lean/CirculantEntropy/Gaussian.lean#L325) |
| Section 4, parity classes and the inequality for translates | [`parallelogram`](../lean/CirculantEntropy/Gaussian.lean#L328) · [`double`](../lean/CirculantEntropy/Gaussian.lean#L351) · [`parity_equal`](../lean/CirculantEntropy/Gaussian.lean#L364) · [`parity_sol`](../lean/CirculantEntropy/Gaussian.lean#L367) · [`strip_nn`](../lean/CirculantEntropy/Gaussian.lean#L377) · [`strip`](../lean/CirculantEntropy/Gaussian.lean#L379) · [`parity_product`](../lean/CirculantEntropy/Gaussian.lean#L384) · [`moment_pair`](../lean/CirculantEntropy/Gaussian.lean#L410) · [`moment_pow`](../lean/CirculantEntropy/Gaussian.lean#L420) · [`moment_pos`](../lean/CirculantEntropy/Gaussian.lean#L431) |
| Section 4, iteration and symmetry of moments | [`boosted`](../lean/CirculantEntropy/Gaussian.lean#L437) · [`wt_neg`](../lean/CirculantEntropy/Gaussian.lean#L486) · [`wt_rot`](../lean/CirculantEntropy/Gaussian.lean#L495) · [`moment_neg`](../lean/CirculantEntropy/Gaussian.lean#L509) · [`moment_rot`](../lean/CirculantEntropy/Gaussian.lean#L515) |
| Section 4, second moment bound and invariant perturbation | [`variance_le`](../lean/CirculantEntropy/Gaussian.lean#L531) · [`var_bound`](../lean/CirculantEntropy/Gaussian.lean#L546) · [`comm_pow`](../lean/CirculantEntropy/Gaussian.lean#L562) · [`move_apply`](../lean/CirculantEntropy/Gaussian.lean#L571) · [`move_comm`](../lean/CirculantEntropy/Gaussian.lean#L575) · [`move_symm`](../lean/CirculantEntropy/Gaussian.lean#L592) · [`move_inner`](../lean/CirculantEntropy/Gaussian.lean#L599) · [`trace_move`](../lean/CirculantEntropy/Gaussian.lean#L604) · [`rate_pos`](../lean/CirculantEntropy/Gaussian.lean#L616) · [`move_bound`](../lean/CirculantEntropy/Gaussian.lean#L619) |
| Section 4, one-sided variation at a maximum | [`shrunk`](../lean/CirculantEntropy/Gaussian.lean#L629) · [`shrink_est`](../lean/CirculantEntropy/Gaussian.lean#L646) · [`shrink_lower`](../lean/CirculantEntropy/Gaussian.lean#L666) · [`diff`](../lean/CirculantEntropy/Gaussian.lean#L686) · [`total_lower`](../lean/CirculantEntropy/Gaussian.lean#L690) · [`scalar_test`](../lean/CirculantEntropy/Gaussian.lean#L705) · [`opt_tilt`](../lean/CirculantEntropy/Gaussian.lean#L727) |
| Section 4, translated sums on an invariant subspace | [`lump_eq`](../lean/CirculantEntropy/Gaussian.lean#L751) · [`lump_sum`](../lean/CirculantEntropy/Gaussian.lean#L756) · [`lump_invar`](../lean/CirculantEntropy/Gaussian.lean#L762) · [`lump_point`](../lean/CirculantEntropy/Gaussian.lean#L770) · [`thick_of`](../lean/CirculantEntropy/Gaussian.lean#L787) · [`normal_nice`](../lean/CirculantEntropy/Gaussian.lean#L819) · [`trace_normal`](../lean/CirculantEntropy/Gaussian.lean#L826) · [`wt_normal`](../lean/CirculantEntropy/Gaussian.lean#L830) · [`mass`](../lean/CirculantEntropy/Gaussian.lean#L838) · [`reverse`](../lean/CirculantEntropy/Gaussian.lean#L842) |

## CirculantEntropy.Ideals

| Proof step | Lean declarations |
| --- | --- |
| Section 5, ideal norms and prime factors | [`cost_nn`](../lean/CirculantEntropy/Ideals.lean#L16) · [`norm_pos`](../lean/CirculantEntropy/Ideals.lean#L17) · [`big`](../lean/CirculantEntropy/Ideals.lean#L19) · [`cost_small`](../lean/CirculantEntropy/Ideals.lean#L23) · [`cost_mul`](../lean/CirculantEntropy/Ideals.lean#L29) · [`prime_card`](../lean/CirculantEntropy/Ideals.lean#L32) · [`prime_cost`](../lean/CirculantEntropy/Ideals.lean#L43) |
| Section 5, finite sums over nonzero integral ideals | [`factor_bound`](../lean/CirculantEntropy/Ideals.lean#L74) · [`bound`](../lean/CirculantEntropy/Ideals.lean#L121) |
| Section 5, upper bound on denominator classes | [`finite_q`](../lean/CirculantEntropy/Ideals.lean#L137) · [`rep_mk`](../lean/CirculantEntropy/Ideals.lean#L142) · [`rep_sep`](../lean/CirculantEntropy/Ideals.lean#L145) · [`denom_count`](../lean/CirculantEntropy/Ideals.lean#L148) |

## CirculantEntropy.Online

| Proof step | Lean declarations |
| --- | --- |
| Corollary 7.1, indices and consistency of the Toeplitz blocks | [`consistent`](../lean/CirculantEntropy/Online.lean#L14) · [`position_bounds`](../lean/CirculantEntropy/Online.lean#L22) · [`same_entry`](../lean/CirculantEntropy/Online.lean#L29) |
| Corollary 7.1, a common vector under fit and separation | [`common`](../lean/CirculantEntropy/Online.lean#L45) · [`simultaneous`](../lean/CirculantEntropy/Online.lean#L63) |

## CirculantEntropy.Packing

| Proof step | Lean declarations |
| --- | --- |
| Section 5, cube integrals and periodization | [`coord_val`](../lean/CirculantEntropy/Packing.lean#L23) · [`coord_inj`](../lean/CirculantEntropy/Packing.lean#L25) · [`cube_sub`](../lean/CirculantEntropy/Packing.lean#L32) · [`cube_meas`](../lean/CirculantEntropy/Packing.lean#L36) · [`cube_vol`](../lean/CirculantEntropy/Packing.lean#L37) · [`cube_const`](../lean/CirculantEntropy/Packing.lean#L40) · [`cube_int`](../lean/CirculantEntropy/Packing.lean#L42) · [`separate`](../lean/CirculantEntropy/Packing.lean#L47) · [`integral_pieces`](../lean/CirculantEntropy/Packing.lean#L60) · [`compact_sums`](../lean/CirculantEntropy/Packing.lean#L86) · [`periodic_lower`](../lean/CirculantEntropy/Packing.lean#L100) |
| Section 5, change of variables for Gaussian integrals | [`gauss_nn`](../lean/CirculantEntropy/Packing.lean#L119) · [`gauss_ct`](../lean/CirculantEntropy/Packing.lean#L120) · [`gauss_prod`](../lean/CirculantEntropy/Packing.lean#L121) · [`gauss_int`](../lean/CirculantEntropy/Packing.lean#L125) · [`integral_gauss`](../lean/CirculantEntropy/Packing.lean#L132) · [`unit_det`](../lean/CirculantEntropy/Packing.lean#L139) · [`integral_comp`](../lean/CirculantEntropy/Packing.lean#L145) · [`sum_pi`](../lean/CirculantEntropy/Packing.lean#L149) · [`geom_sum`](../lean/CirculantEntropy/Packing.lean#L164) |
| Section 5, the lattice in paired coordinates | [`lat_val`](../lean/CirculantEntropy/Packing.lean#L172) · [`lat_inj`](../lean/CirculantEntropy/Packing.lean#L174) · [`lat_decay`](../lean/CirculantEntropy/Packing.lean#L177) · [`fst_pair`](../lean/CirculantEntropy/Packing.lean#L203) · [`snd_pair`](../lean/CirculantEntropy/Packing.lean#L205) · [`pair_eta`](../lean/CirculantEntropy/Packing.lean#L207) · [`block_det`](../lean/CirculantEntropy/Packing.lean#L223) · [`embed_bump`](../lean/CirculantEntropy/Packing.lean#L242) · [`embed_pair`](../lean/CirculantEntropy/Packing.lean#L249) |
| Section 5, estimates on sections | [`kernel_int`](../lean/CirculantEntropy/Packing.lean#L258) · [`kernel_ct`](../lean/CirculantEntropy/Packing.lean#L270) · [`kernel_nn`](../lean/CirculantEntropy/Packing.lean#L272) · [`slice`](../lean/CirculantEntropy/Packing.lean#L275) · [`coord_pair`](../lean/CirculantEntropy/Packing.lean#L316) · [`split_coord`](../lean/CirculantEntropy/Packing.lean#L319) |
| Section 5, exclusion of full and vertical sections | [`not_full`](../lean/CirculantEntropy/Packing.lean#L323) · [`not_vertical`](../lean/CirculantEntropy/Packing.lean#L334) · [`nonzero_vec`](../lean/CirculantEntropy/Packing.lean#L351) |
| Section 5, a bound on the graph of a slope | [`graph_bound`](../lean/CirculantEntropy/Packing.lean#L360) |

## CirculantEntropy.PartialRows

| Proof step | Lean declarations |
| --- | --- |
| Section 1, strict size cutoff and the original range | [`exp_ten`](../lean/CirculantEntropy/PartialRows.lean#L21) · [`cutoff`](../lean/CirculantEntropy/PartialRows.lean#L30) · [`rows_pos`](../lean/CirculantEntropy/PartialRows.lean#L50) · [`source`](../lean/CirculantEntropy/PartialRows.lean#L57) |

## CirculantEntropy.RealProduct

| Proof step | Lean declarations |
| --- | --- |
| Section 8, real embedding and entropy | [`entropy_injective`](../lean/CirculantEntropy/RealProduct.lean#L22) · [`real_agrees`](../lean/CirculantEntropy/RealProduct.lean#L37) · [`real_bound`](../lean/CirculantEntropy/RealProduct.lean#L50) |

## CirculantEntropy.SignedShift

| Proof step | Lean declarations |
| --- | --- |
| Sections 3 and 5, multiplication modulo z^m+1 and roots | [`T_val`](../lean/CirculantEntropy/SignedShift.lean#L22) · [`T_sub`](../lean/CirculantEntropy/SignedShift.lean#L25) · [`ev_mul`](../lean/CirculantEntropy/SignedShift.lean#L34) · [`half_neg`](../lean/CirculantEntropy/SignedShift.lean#L55) · [`prim`](../lean/CirculantEntropy/SignedShift.lean#L63) · [`root_pow`](../lean/CirculantEntropy/SignedShift.lean#L64) · [`root_norm`](../lean/CirculantEntropy/SignedShift.lean#L66) · [`root_nz`](../lean/CirculantEntropy/SignedShift.lean#L68) · [`root_flip`](../lean/CirculantEntropy/SignedShift.lean#L70) |
| Section 5, orthogonality on pairs of roots | [`root_sum`](../lean/CirculantEntropy/SignedShift.lean#L77) · [`half_sum`](../lean/CirculantEntropy/SignedShift.lean#L93) · [`col_zero`](../lean/CirculantEntropy/SignedShift.lean#L109) · [`col_eq`](../lean/CirculantEntropy/SignedShift.lean#L118) · [`mat_re`](../lean/CirculantEntropy/SignedShift.lean#L139) · [`mat_im`](../lean/CirculantEntropy/SignedShift.lean#L142) · [`lpos`](../lean/CirculantEntropy/SignedShift.lean#L145) · [`ortho`](../lean/CirculantEntropy/SignedShift.lean#L146) |
| Section 5, coordinate transformation and isometry | [`F_det`](../lean/CirculantEntropy/SignedShift.lean#L159) · [`F_sqn`](../lean/CirculantEntropy/SignedShift.lean#L165) · [`F_re`](../lean/CirculantEntropy/SignedShift.lean#L171) · [`F_im`](../lean/CirculantEntropy/SignedShift.lean#L177) · [`ev_ext`](../lean/CirculantEntropy/SignedShift.lean#L184) · [`F_pair`](../lean/CirculantEntropy/SignedShift.lean#L196) · [`parseval`](../lean/CirculantEntropy/SignedShift.lean#L201) |
| Section 5, multiplication and its spectral bound | [`T_comm`](../lean/CirculantEntropy/SignedShift.lean#L206) · [`T_assoc`](../lean/CirculantEntropy/SignedShift.lean#L210) · [`spec_lower`](../lean/CirculantEntropy/SignedShift.lean#L214) |
| Section 5, separated real integrals and a majorant for the fourth power | [`rad_pos`](../lean/CirculantEntropy/SignedShift.lean#L230) · [`sep_ct`](../lean/CirculantEntropy/SignedShift.lean#L233) · [`sep_int`](../lean/CirculantEntropy/SignedShift.lean#L235) · [`sep_eval`](../lean/CirculantEntropy/SignedShift.lean#L240) · [`boundJ`](../lean/CirculantEntropy/SignedShift.lean#L250) · [`tail_pos`](../lean/CirculantEntropy/SignedShift.lean#L271) · [`tail_ct`](../lean/CirculantEntropy/SignedShift.lean#L272) · [`rad_le`](../lean/CirculantEntropy/SignedShift.lean#L273) · [`tail_int`](../lean/CirculantEntropy/SignedShift.lean#L280) · [`tail_upper`](../lean/CirculantEntropy/SignedShift.lean#L286) · [`env_ct`](../lean/CirculantEntropy/SignedShift.lean#L305) · [`env_nn`](../lean/CirculantEntropy/SignedShift.lean#L309) · [`env_J`](../lean/CirculantEntropy/SignedShift.lean#L310) · [`env_int`](../lean/CirculantEntropy/SignedShift.lean#L317) |

## CirculantEntropy.SourceComparison

| Proof step | Lean declarations |
| --- | --- |
| Sections 1 and 8, the source problem | [`correlation`](../lean/CirculantEntropy/SourceComparison.lean#L19) · [`catalogue_iff_all`](../lean/CirculantEntropy/SourceComparison.lean#L28) · [`original_of_catalogue`](../lean/CirculantEntropy/SourceComparison.lean#L38) · [`original`](../lean/CirculantEntropy/SourceComparison.lean#L42) |
| Section 7, constants and powers of two | [`cjs`](../lean/CirculantEntropy/SourceComparison.lean#L51) · [`width_pow`](../lean/CirculantEntropy/SourceComparison.lean#L61) · [`power_matrix`](../lean/CirculantEntropy/SourceComparison.lean#L67) |
| Section 8, entropy retained by the first row | [`first_injective`](../lean/CirculantEntropy/SourceComparison.lean#L81) · [`entropy_bits`](../lean/CirculantEntropy/SourceComparison.lean#L90) · [`entropy_matrix`](../lean/CirculantEntropy/SourceComparison.lean#L95) |

## CirculantEntropy.Toeplitz

| Proof step | Lean declarations |
| --- | --- |
| Section 7, entropy of consecutive blocks | [`pair_le`](../lean/CirculantEntropy/Toeplitz.lean#L33) · [`prefix_le`](../lean/CirculantEntropy/Toeplitz.lean#L69) · [`split_le`](../lean/CirculantEntropy/Toeplitz.lean#L78) · [`many_le`](../lean/CirculantEntropy/Toeplitz.lean#L93) |
| Theorem 1.2, size inequalities | [`sizes`](../lean/CirculantEntropy/Toeplitz.lean#L112) |
| Section 7, Toeplitz diagonals and cyclic shifts | [`mod_shift`](../lean/CirculantEntropy/Toeplitz.lean#L162) · [`diagonals`](../lean/CirculantEntropy/Toeplitz.lean#L171) · [`selected_block`](../lean/CirculantEntropy/Toeplitz.lean#L187) · [`rotate_twice`](../lean/CirculantEntropy/Toeplitz.lean#L205) · [`stationary`](../lean/CirculantEntropy/Toeplitz.lean#L216) |
| Theorem 1.2, first-row average and existence | [`projected`](../lean/CirculantEntropy/Toeplitz.lean#L228) · [`long_average`](../lean/CirculantEntropy/Toeplitz.lean#L235) · [`average`](../lean/CirculantEntropy/Toeplitz.lean#L250) · [`fixed_row`](../lean/CirculantEntropy/Toeplitz.lean#L260) |
| Section 7, explicit constants and all heights | [`conjecture_one`](../lean/CirculantEntropy/Toeplitz.lean#L275) · [`all_heights`](../lean/CirculantEntropy/Toeplitz.lean#L288) |

## CirculantEntropy.TwoBits

| Proof step | Lean declarations |
| --- | --- |
| Section 8, two-bit example and exact fibre computation | [`period_two`](../lean/CirculantEntropy/TwoBits.lean#L16) · [`count_eq`](../lean/CirculantEntropy/TwoBits.lean#L24) · [`tally`](../lean/CirculantEntropy/TwoBits.lean#L28) · [`collision`](../lean/CirculantEntropy/TwoBits.lean#L34) · [`information`](../lean/CirculantEntropy/TwoBits.lean#L38) · [`conditioned`](../lean/CirculantEntropy/TwoBits.lean#L47) · [`at_rows`](../lean/CirculantEntropy/TwoBits.lean#L54) |

[Binary.lean](../lean/CirculantEntropy/Binary.lean) also contains six private helper theorems. These are checked when the module is built and replayed when used, without separate public targets.
