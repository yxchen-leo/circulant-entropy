# Public Lean declarations

[Theorem map](theorem-map.md) · [Audit](../lean/audit.json) · [Proof entry point](../lean/Solution.lean)

## Independently stated results

The 25 declarations in this table have separate specifications in [Challenge](../lean/Challenge.lean). Each link gives the source of the proof.

| Statement or proof step | Declaration |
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
| MathOverflow 176987. Eventual bound with 0 < s < n, first rows and real products | [`CirculantClaim.original`](../lean/Solution.lean#L146) |
| MathOverflow 176987. The real-product assertion for every n at least 22027 | [`CirculantClaim.real_bound`](../lean/Solution.lean#L149) |
| Section 2. Conditional entropy for log n at most 99 | [`CirculantClaim.parity_range`](../lean/Solution.lean#L155) |
| Section 2. Conditional entropy for 99 < log n ≤ 250 | [`CirculantClaim.middle_range`](../lean/Solution.lean#L160) |
| Equation (1.4). Shared-input pair count after clearing the normalization | [`CirculantClaim.collisions`](../lean/Solution.lean#L165) |
| Section 7. Matrix bound for every natural height, with zero width at heights zero and one | [`CirculantClaim.all_heights`](../lean/Solution.lean#L171) |
| Clifford, Jalsenius and Sach, Conjecture 1. One pair of positive constants for every positive height | [`CirculantClaim.cjs`](../lean/Solution.lean#L177) |
| Section 7. Exact width at a power of two | [`CirculantClaim.width_pow`](../lean/Solution.lean#L183) |
| Section 7. A Toeplitz matrix of height 2^e and width e times 2^e | [`CirculantClaim.power_matrix`](../lean/Solution.lean#L186) |
| Corollary 7.1, Step 1. One binary vector realizing high-entropy blocks at all prescribed separated scales | [`CirculantClaim.simultaneous`](../lean/Solution.lean#L192) |
| Section 8. Conditional entropy 11/8 bits and shared-input collision probability 15/32 | [`CirculantClaim.two_bits`](../lean/Solution.lean#L203) |
| Corollary 7.1. For N ≥ 2^64 there is one binary F for all w ≥ 1 and all exact algorithms in the stated model. Some input has expected total probe count at least N(log₂ N)²/(2073600 w log₂ log₂ N). | [`CirculantClaim.online`](../lean/Solution.lean#L310) |
| Section 1. Range and entropy upper bounds for every positive string length and every row count, and the necessary row count for n/10 bits. | [`CirculantClaim.row_count`](../lean/Solution.lean#L330) |
| Section 2. Exact annihilation count for every nonzero row and strict bounds for failure of full row rank in the 22 blocks. | [`CirculantClaim.block_count`](../lean/Solution.lean#L352) |

## Supporting results

The other 479 declarations have axiom reports and kernel checks. The independent comparison covers the first table.

| Statement or proof step | Declaration |
| --- | --- |
| Section 2, kernel of the binary projection. circShiftIdx_eq_sub | [`OMA.S_mo_176987.circShiftIdx_eq_sub`](../lean/CirculantEntropy/Binary.lean#L18) |
| Section 2, kernel of the binary projection. circKernel_card_le | [`OMA.S_mo_176987.circKernel_card_le`](../lean/CirculantEntropy/Binary.lean#L28) |
| Section 2, information and fibre inequalities. fibre_le_of_eq_imp | [`OMA.S_mo_176987.fibre_le_of_eq_imp`](../lean/CirculantEntropy/Binary.lean#L129) |
| Section 2, information and fibre inequalities. fibre_le_comp | [`OMA.S_mo_176987.fibre_le_comp`](../lean/CirculantEntropy/Binary.lean#L137) |
| Section 2, information and fibre inequalities. entropy_eq_average_information | [`OMA.S_mo_176987.entropy_eq_average_information`](../lean/CirculantEntropy/Binary.lean#L146) |
| Section 2, information and fibre inequalities. entropy_le_of_fibre_le | [`OMA.S_mo_176987.entropy_le_of_fibre_le`](../lean/CirculantEntropy/Binary.lean#L170) |
| Section 2, information and fibre inequalities. entropy_comp_le | [`OMA.S_mo_176987.entropy_comp_le`](../lean/CirculantEntropy/Binary.lean#L185) |
| Section 2, information and fibre inequalities. entropy_ge_of_fibre_le_real | [`OMA.S_mo_176987.entropy_ge_of_fibre_le_real`](../lean/CirculantEntropy/Binary.lean#L191) |
| Section 2, information and fibre inequalities. le_entropy_of_rpow_mul_fibre_le | [`OMA.S_mo_176987.le_entropy_of_rpow_mul_fibre_le`](../lean/CirculantEntropy/Binary.lean#L205) |
| Section 2, information and fibre inequalities. le_entropy_of_pow_mul_fibre_le | [`OMA.S_mo_176987.le_entropy_of_pow_mul_fibre_le`](../lean/CirculantEntropy/Binary.lean#L219) |
| Section 2, information and fibre inequalities. le_entropy_of_pow_mul_comp_fibre_le | [`OMA.S_mo_176987.le_entropy_of_pow_mul_comp_fibre_le`](../lean/CirculantEntropy/Binary.lean#L227) |
| Section 2, expansion over binary characters. fibre_binaryMatrix_mul_pow_eq | [`OMA.S_mo_176987.fibre_binaryMatrix_mul_pow_eq`](../lean/CirculantEntropy/Binary.lean#L286) |
| Section 2, expansion over binary characters. fibre_binaryMatrix_mul_pow_le | [`OMA.S_mo_176987.fibre_binaryMatrix_mul_pow_le`](../lean/CirculantEntropy/Binary.lean#L340) |
| Section 2, projection of fibres and prefix entropy. injective_bit | [`OMA.S_mo_176987.injective_bit`](../lean/CirculantEntropy/Binary.lean#L382) |
| Section 2, projection of fibres and prefix entropy. fibres_project | [`OMA.S_mo_176987.fibres_project`](../lean/CirculantEntropy/Binary.lean#L390) |
| Section 2, projection of fibres and prefix entropy. scaled_fibre_le | [`OMA.S_mo_176987.scaled_fibre_le`](../lean/CirculantEntropy/Binary.lean#L402) |
| Section 2, projection of fibres and prefix entropy. output_fibre_bound | [`OMA.S_mo_176987.output_fibre_bound`](../lean/CirculantEntropy/Binary.lean#L415) |
| Section 2, projection of fibres and prefix entropy. entropy_prefix | [`OMA.S_mo_176987.entropy_prefix`](../lean/CirculantEntropy/Binary.lean#L423) |
| Section 2, projection of fibres and prefix entropy. entropy_log_le_99 | [`OMA.S_mo_176987.entropy_log_le_99`](../lean/CirculantEntropy/Binary.lean#L443) |
| Section 1, splitting the catalogue proof at log n = 99. close | [`Circulant.close`](../lean/CirculantEntropy/Binary.lean#L495) |
| Section 1, collision entropy and change of variables. collision_entropy | [`Circulant.Conditional.collision_entropy`](../lean/CirculantEntropy/ConditionalEntropy.lean#L32) |
| Section 1, collision entropy and change of variables. change_input | [`Circulant.Conditional.change_input`](../lean/CirculantEntropy/ConditionalEntropy.lean#L68) |
| Section 1, reversal and interchange of the two inputs. shift_val | [`Circulant.Conditional.shift_val`](../lean/CirculantEntropy/ConditionalEntropy.lean#L82) |
| Section 1, reversal and interchange of the two inputs. reflect_twice | [`Circulant.Conditional.reflect_twice`](../lean/CirculantEntropy/ConditionalEntropy.lean#L92) |
| Section 1, reversal and interchange of the two inputs. swapped | [`Circulant.Conditional.swapped`](../lean/CirculantEntropy/ConditionalEntropy.lean#L111) |
| Equation (1.2). Equivalence of the two conditionings by reversal | [`Circulant.Conditional.interchange`](../lean/CirculantEntropy/ConditionalEntropy.lean#L122) |
| Section 2, parity and short prefixes. sub_inj | [`Circulant.Conditional.sub_inj`](../lean/CirculantEntropy/ConditionalEntropy.lean#L144) |
| Section 2, parity and short prefixes. pair_slice | [`Circulant.Conditional.pair_slice`](../lean/CirculantEntropy/ConditionalEntropy.lean#L153) |
| Section 2, parity and short prefixes. par_bound | [`Circulant.Conditional.par_bound`](../lean/CirculantEntropy/ConditionalEntropy.lean#L176) |
| Section 2, parity and short prefixes. via_prefix | [`Circulant.Conditional.via_prefix`](../lean/CirculantEntropy/ConditionalEntropy.lean#L183) |
| Section 2, parity and short prefixes. two | [`Circulant.Conditional.two`](../lean/CirculantEntropy/ConditionalEntropy.lean#L198) |
| Section 2, parity and short prefixes. small | [`Circulant.Conditional.small`](../lean/CirculantEntropy/ConditionalEntropy.lean#L209) |
| Section 2, intermediate range of the conditional estimate. medium | [`Circulant.Conditional.medium`](../lean/CirculantEntropy/ConditionalEntropy.lean#L249) |
| Section 6, choice of the projection dimension and constants. log_loss | [`Circulant.Conditional.log_loss`](../lean/CirculantEntropy/ConditionalEntropy.lean#L300) |
| Section 6, choice of the projection dimension and constants. pick_size | [`Circulant.Conditional.pick_size`](../lean/CirculantEntropy/ConditionalEntropy.lean#L311) |
| Section 6, choice of the projection dimension and constants. numeric | [`Circulant.Conditional.numeric`](../lean/CirculantEntropy/ConditionalEntropy.lean#L348) |
| Equation (1.4). Shared-input pair count after clearing the normalization | [`Circulant.Conditional.fewer_collisions`](../lean/CirculantEntropy/ConditionalEntropy.lean#L381) |
| Theorem 1.1 at s ≥ s₁(n) for log n greater than 250 | [`Circulant.Conditional.fewer_rows`](../lean/CirculantEntropy/ConditionalEntropy.lean#L405) |
| Theorem 1.1 at s₀(n). Both inequalities for entropy given the second string | [`Circulant.Conditional.all_n`](../lean/CirculantEntropy/ConditionalEntropy.lean#L416) |
| Section 2, binary range. small | [`Circulant.small`](../lean/CirculantEntropy/Entropy.lean#L13) |
| Section 1, finite entropy and collisions. fibpos | [`Circulant.fibpos`](../lean/CirculantEntropy/Entropy.lean#L17) |
| Section 1, finite entropy and collisions. sum_fib | [`Circulant.sum_fib`](../lean/CirculantEntropy/Entropy.lean#L21) |
| Section 1, finite entropy and collisions. fib_prod | [`Circulant.fib_prod`](../lean/CirculantEntropy/Entropy.lean#L28) |
| Section 1, finite entropy and collisions. info_sum | [`Circulant.info_sum`](../lean/CirculantEntropy/Entropy.lean#L36) |
| Section 1, finite entropy and collisions. conditioned | [`Circulant.conditioned`](../lean/CirculantEntropy/Entropy.lean#L65) |
| Section 1, finite entropy and collisions. pairs_entropy | [`Circulant.pairs_entropy`](../lean/CirculantEntropy/Entropy.lean#L91) |
| Section 1, finite entropy and collisions. sizeBits | [`Circulant.sizeBits`](../lean/CirculantEntropy/Entropy.lean#L129) |
| Section 1, finite entropy and collisions. reducePairs | [`Circulant.reducePairs`](../lean/CirculantEntropy/Entropy.lean#L131) |
| Section 2, discrete Fourier inversion and the moment of order 22. chi_sum | [`Circulant.chi_sum`](../lean/CirculantEntropy/Entropy.lean#L145) |
| Section 2, discrete Fourier inversion and the moment of order 22. chi_orth | [`Circulant.chi_orth`](../lean/CirculantEntropy/Entropy.lean#L152) |
| Section 2, discrete Fourier inversion and the moment of order 22. chi_orth_pi | [`Circulant.chi_orth_pi`](../lean/CirculantEntropy/Entropy.lean#L157) |
| Section 2, discrete Fourier inversion and the moment of order 22. fac_nonneg | [`Circulant.fac_nonneg`](../lean/CirculantEntropy/Entropy.lean#L169) |
| Section 2, discrete Fourier inversion and the moment of order 22. fac_le | [`Circulant.fac_le`](../lean/CirculantEntropy/Entropy.lean#L170) |
| Section 2, discrete Fourier inversion and the moment of order 22. fac_pow | [`Circulant.fac_pow`](../lean/CirculantEntropy/Entropy.lean#L174) |
| Section 2, discrete Fourier inversion and the moment of order 22. fac_moment | [`Circulant.fac_moment`](../lean/CirculantEntropy/Entropy.lean#L190) |
| Section 2, discrete Fourier inversion and the moment of order 22. charcol_sum | [`Circulant.charcol_sum`](../lean/CirculantEntropy/Entropy.lean#L211) |
| Section 2, discrete Fourier inversion and the moment of order 22. fibre_fourier | [`Circulant.fibre_fourier`](../lean/CirculantEntropy/Entropy.lean#L233) |
| Section 2, products over blocks and the atom bound. hc | [`Circulant.hc`](../lean/CirculantEntropy/Entropy.lean#L253) |
| Section 2, products over blocks and the atom bound. unon | [`Circulant.unon`](../lean/CirculantEntropy/Entropy.lean#L254) |
| Section 2, products over blocks and the atom bound. ule | [`Circulant.ule`](../lean/CirculantEntropy/Entropy.lean#L255) |
| Section 2, products over blocks and the atom bound. umoment | [`Circulant.umoment`](../lean/CirculantEntropy/Entropy.lean#L256) |
| Section 2, products over blocks and the atom bound. amgm22 | [`Circulant.amgm22`](../lean/CirculantEntropy/Entropy.lean#L259) |
| Section 2, products over blocks and the atom bound. block_bound | [`Circulant.block_bound`](../lean/CirculantEntropy/Entropy.lean#L272) |
| Section 2, products over blocks and the atom bound. block_sum | [`Circulant.block_sum`](../lean/CirculantEntropy/Entropy.lean#L280) |
| Section 2, products over blocks and the atom bound. atom_bound | [`Circulant.atom_bound`](../lean/CirculantEntropy/Entropy.lean#L294) |
| Section 2, products over blocks and the atom bound. c_le | [`Circulant.c_le`](../lean/CirculantEntropy/Entropy.lean#L312) |
| Section 2, products over blocks and the atom bound. fac_entropy | [`Circulant.fac_entropy`](../lean/CirculantEntropy/Entropy.lean#L319) |
| Section 2, passage from binary rank to injectivity modulo sixteen. lift8_add | [`Circulant.lift8_add`](../lean/CirculantEntropy/Entropy.lean#L348) |
| Section 2, passage from binary rank to injectivity modulo sixteen. lift8_bit | [`Circulant.lift8_bit`](../lean/CirculantEntropy/Entropy.lean#L349) |
| Section 2, passage from binary rank to injectivity modulo sixteen. lift8_inj | [`Circulant.lift8_inj`](../lean/CirculantEntropy/Entropy.lean#L351) |
| Section 2, passage from binary rank to injectivity modulo sixteen. lift8_sum | [`Circulant.lift8_sum`](../lean/CirculantEntropy/Entropy.lean#L352) |
| Section 2, passage from binary rank to injectivity modulo sixteen. mod2_to_16 | [`Circulant.mod2_to_16`](../lean/CirculantEntropy/Entropy.lean#L359) |
| Section 2, rank and location of the good blocks. blockKernel | [`Circulant.blockKernel`](../lean/CirculantEntropy/Entropy.lean#L396) |
| Section 2, rank and location of the good blocks. start_end | [`Circulant.start_end`](../lean/CirculantEntropy/Entropy.lean#L493) |
| Section 2, rank and location of the good blocks. block_inj | [`Circulant.block_inj`](../lean/CirculantEntropy/Entropy.lean#L505) |
| Section 2, rank and location of the good blocks. good_blocks | [`Circulant.good_blocks`](../lean/CirculantEntropy/Entropy.lean#L520) |
| Section 2, conditional averaging and the second finite range. comm_entropy | [`Circulant.comm_entropy`](../lean/CirculantEntropy/Entropy.lean#L563) |
| Section 2, conditional averaging and the second finite range. nonneg_entropy | [`Circulant.nonneg_entropy`](../lean/CirculantEntropy/Entropy.lean#L577) |
| Section 2, conditional averaging and the second finite range. good_entropy | [`Circulant.good_entropy`](../lean/CirculantEntropy/Entropy.lean#L583) |
| Section 2, conditional averaging and the second finite range. medium | [`Circulant.medium`](../lean/CirculantEntropy/Entropy.lean#L600) |
| Section 2, conditional averaging and the second finite range. through250 | [`Circulant.through250`](../lean/CirculantEntropy/Entropy.lean#L646) |
| Section 6, dimensions and the large range of the unconditional estimate. finish | [`Circulant.finish`](../lean/CirculantEntropy/Entropy.lean#L652) |
| Section 6, dimensions and the large range of the unconditional estimate. log_little | [`Circulant.log_little`](../lean/CirculantEntropy/Entropy.lean#L666) |
| Section 6, dimensions and the large range of the unconditional estimate. choose_m | [`Circulant.choose_m`](../lean/CirculantEntropy/Entropy.lean#L675) |
| Section 6, dimensions and the large range of the unconditional estimate. numerical | [`Circulant.numerical`](../lean/CirculantEntropy/Entropy.lean#L712) |
| Section 6, dimensions and the large range of the unconditional estimate. large_n | [`Circulant.large_n`](../lean/CirculantEntropy/Entropy.lean#L742) |
| Section 8. Unconditional entropy for all n at least two in the catalogue convention | [`OMA.solution`](../lean/CirculantEntropy/Entropy.lean#L760) |
| Section 8. Unconditional bound with the unused existential removed | [`entropy_all_n`](../lean/CirculantEntropy/Entropy.lean#L764) |
| Theorem 1.1, prefixes and both ranges. monotone | [`EntropyPaper.monotone`](../lean/CirculantEntropy/EntropyTheorems.lean#L26) |
| Theorem 1.1. Conditional and unconditional bounds throughout both ranges | [`EntropyPaper.correlations`](../lean/CirculantEntropy/EntropyTheorems.lean#L42) |
| Theorem 1.2. A single matrix with both lower bounds | [`EntropyPaper.toeplitz`](../lean/CirculantEntropy/EntropyTheorems.lean#L54) |
| Section 5, arithmetic of the power basis. vec_val | [`Negacyclic.Frame.vec_val`](../lean/CirculantEntropy/Exceptional.lean#L43) |
| Section 5, arithmetic of the power basis. vec_inj | [`Negacyclic.Frame.vec_inj`](../lean/CirculantEntropy/Exceptional.lean#L45) |
| Section 5, arithmetic of the power basis. finrank | [`Negacyclic.Frame.finrank`](../lean/CirculantEntropy/Exceptional.lean#L48) |
| Section 5, arithmetic of the power basis. vec_pow | [`Negacyclic.Frame.vec_pow`](../lean/CirculantEntropy/Exceptional.lean#L51) |
| Section 5, arithmetic of the power basis. ev_pow | [`Negacyclic.Frame.ev_pow`](../lean/CirculantEntropy/Exceptional.lean#L56) |
| Section 5, arithmetic of the power basis. ev_unit | [`Negacyclic.Frame.ev_unit`](../lean/CirculantEntropy/Exceptional.lean#L59) |
| Section 5, arithmetic of the power basis. ev_power | [`Negacyclic.Frame.ev_power`](../lean/CirculantEntropy/Exceptional.lean#L63) |
| Section 5, arithmetic of the power basis. vec_one | [`Negacyclic.Frame.vec_one`](../lean/CirculantEntropy/Exceptional.lean#L77) |
| Section 5, arithmetic of the power basis. vec_prod_pow | [`Negacyclic.Frame.vec_prod_pow`](../lean/CirculantEntropy/Exceptional.lean#L83) |
| Section 5, arithmetic of the power basis. extend | [`Negacyclic.Frame.extend`](../lean/CirculantEntropy/Exceptional.lean#L90) |
| Section 5, arithmetic of the power basis. vec_prod | [`Negacyclic.Frame.vec_prod`](../lean/CirculantEntropy/Exceptional.lean#L100) |
| Section 5, arithmetic of the power basis. vec_nat | [`Negacyclic.Frame.vec_nat`](../lean/CirculantEntropy/Exceptional.lean#L107) |
| Section 5, arithmetic of the power basis. regular | [`Negacyclic.Frame.regular`](../lean/CirculantEntropy/Exceptional.lean#L111) |
| Section 5, denominators and their translates. den_iff | [`Negacyclic.Frame.den_iff`](../lean/CirculantEntropy/Exceptional.lean#L134) |
| Section 5, denominators and their translates. class_bound | [`Negacyclic.Frame.class_bound`](../lean/CirculantEntropy/Exceptional.lean#L137) |
| Section 5, denominators and their translates. den_sub_vec | [`Negacyclic.Frame.den_sub_vec`](../lean/CirculantEntropy/Exceptional.lean#L159) |
| Section 5, denominators and their translates. weight_nn | [`Negacyclic.Frame.weight_nn`](../lean/CirculantEntropy/Exceptional.lean#L168) |
| Section 5, denominators and their translates. small_sum | [`Negacyclic.Frame.small_sum`](../lean/CirculantEntropy/Exceptional.lean#L169) |
| Section 5, denominators and their translates. rem_mem | [`Negacyclic.Frame.rem_mem`](../lean/CirculantEntropy/Exceptional.lean#L206) |
| Section 5, denominators and their translates. den_rem | [`Negacyclic.Frame.den_rem`](../lean/CirculantEntropy/Exceptional.lean#L212) |
| Section 5, summation of the continuous majorant. major_ct | [`Negacyclic.Frame.major_ct`](../lean/CirculantEntropy/Exceptional.lean#L217) |
| Section 5, summation of the continuous majorant. major_nn | [`Negacyclic.Frame.major_nn`](../lean/CirculantEntropy/Exceptional.lean#L220) |
| Section 5, summation of the continuous majorant. local_sum | [`Negacyclic.Frame.local_sum`](../lean/CirculantEntropy/Exceptional.lean#L224) |
| Section 5, summation of the continuous majorant. all_sum | [`Negacyclic.Frame.all_sum`](../lean/CirculantEntropy/Exceptional.lean#L250) |
| Section 5, summation of the continuous majorant. dominates | [`Negacyclic.Frame.dominates`](../lean/CirculantEntropy/Exceptional.lean#L267) |
| Section 5, coordinates and invariance under the signed shift. z_isometry | [`Negacyclic.Frame.z_isometry`](../lean/CirculantEntropy/Exceptional.lean#L276) |
| Section 5, coordinates and invariance under the signed shift. rot0_pair | [`Negacyclic.Frame.rot0_pair`](../lean/CirculantEntropy/Exceptional.lean#L298) |
| Section 5, coordinates and invariance under the signed shift. rot0_norm | [`Negacyclic.Frame.rot0_norm`](../lean/CirculantEntropy/Exceptional.lean#L305) |
| Section 5, coordinates and invariance under the signed shift. rot_power | [`Negacyclic.Frame.rot_power`](../lean/CirculantEntropy/Exceptional.lean#L322) |
| Section 5, coordinates and invariance under the signed shift. rot_period | [`Negacyclic.Frame.rot_period`](../lean/CirculantEntropy/Exceptional.lean#L333) |
| Section 5, coordinates and invariance under the signed shift. vec_decode | [`Negacyclic.Frame.vec_decode`](../lean/CirculantEntropy/Exceptional.lean#L342) |
| Section 5, coordinates and invariance under the signed shift. lat_pair | [`Negacyclic.Frame.lat_pair`](../lean/CirculantEntropy/Exceptional.lean#L345) |
| Section 5, coordinates and invariance under the signed shift. rot_preserves | [`Negacyclic.Frame.rot_preserves`](../lean/CirculantEntropy/Exceptional.lean#L350) |
| Section 5, invariant sections and the graph of a slope. vec_sum | [`Negacyclic.Frame.vec_sum`](../lean/CirculantEntropy/Exceptional.lean#L374) |
| Section 5, invariant sections and the graph of a slope. inside_sub | [`Negacyclic.Frame.inside_sub`](../lean/CirculantEntropy/Exceptional.lean#L383) |
| Section 5, invariant sections and the graph of a slope. inside_sum | [`Negacyclic.Frame.inside_sum`](../lean/CirculantEntropy/Exceptional.lean#L388) |
| Section 5, invariant sections and the graph of a slope. line_span | [`Negacyclic.Frame.line_span`](../lean/CirculantEntropy/Exceptional.lean#L394) |
| Section 5, invariant sections and the graph of a slope. vert | [`Negacyclic.Frame.vert`](../lean/CirculantEntropy/Exceptional.lean#L412) |
| Section 5, invariant sections and the graph of a slope. no_vertical | [`Negacyclic.Frame.no_vertical`](../lean/CirculantEntropy/Exceptional.lean#L420) |
| Section 5, invariant sections and the graph of a slope. graph | [`Negacyclic.Frame.graph`](../lean/CirculantEntropy/Exceptional.lean#L439) |
| Section 5, large mass and the integral over the cube. large | [`Negacyclic.Frame.large`](../lean/CirculantEntropy/Exceptional.lean#L478) |
| Section 5. Exceptional contribution to the integral of a continuous function | [`Negacyclic.Frame.exceptional`](../lean/CirculantEntropy/Exceptional.lean#L515) |
| Section 3, characters, periodic Gaussian and summability. chi_cont | [`Osc.chi_cont`](../lean/CirculantEntropy/Fourier.lean#L16) |
| Section 3, characters, periodic Gaussian and summability. chi_zero | [`Osc.chi_zero`](../lean/CirculantEntropy/Fourier.lean#L17) |
| Section 3, characters, periodic Gaussian and summability. chi_norm | [`Osc.chi_norm`](../lean/CirculantEntropy/Fourier.lean#L18) |
| Section 3, characters, periodic Gaussian and summability. chi_add | [`Osc.chi_add`](../lean/CirculantEntropy/Fourier.lean#L19) |
| Section 3, characters, periodic Gaussian and summability. chi_neg | [`Osc.chi_neg`](../lean/CirculantEntropy/Fourier.lean#L21) |
| Section 3, characters, periodic Gaussian and summability. chi_sub | [`Osc.chi_sub`](../lean/CirculantEntropy/Fourier.lean#L24) |
| Section 3, characters, periodic Gaussian and summability. g_pos | [`Osc.g_pos`](../lean/CirculantEntropy/Fourier.lean#L26) |
| Section 3, characters, periodic Gaussian and summability. g_sum | [`Osc.g_sum`](../lean/CirculantEntropy/Fourier.lean#L27) |
| Section 3, characters, periodic Gaussian and summability. win_nn | [`Osc.win_nn`](../lean/CirculantEntropy/Fourier.lean#L39) |
| Section 3, characters, periodic Gaussian and summability. phase_sum | [`Osc.phase_sum`](../lean/CirculantEntropy/Fourier.lean#L40) |
| Section 3, characters, periodic Gaussian and summability. one_dim | [`Osc.one_dim`](../lean/CirculantEntropy/Fourier.lean#L46) |
| Section 3, characters, periodic Gaussian and summability. chi_sum | [`Osc.chi_sum`](../lean/CirculantEntropy/Fourier.lean#L71) |
| Section 3, characters, periodic Gaussian and summability. lump_nn | [`Osc.lump_nn`](../lean/CirculantEntropy/Fourier.lean#L78) |
| Section 3, characters, periodic Gaussian and summability. lump_sum | [`Osc.lump_sum`](../lean/CirculantEntropy/Fourier.lean#L79) |
| Section 3, characters, periodic Gaussian and summability. dot_sub | [`Osc.dot_sub`](../lean/CirculantEntropy/Fourier.lean#L86) |
| Section 3, characters, periodic Gaussian and summability. dot_add | [`Osc.dot_add`](../lean/CirculantEntropy/Fourier.lean#L88) |
| Section 3, characters, periodic Gaussian and summability. rho_pos | [`Osc.rho_pos`](../lean/CirculantEntropy/Fourier.lean#L91) |
| Section 3, Gaussian Fourier expansion and the block sum. poisson | [`Osc.poisson`](../lean/CirculantEntropy/Fourier.lean#L93) |
| Section 3, Gaussian Fourier expansion and the block sum. mass_sum | [`Osc.mass_sum`](../lean/CirculantEntropy/Fourier.lean#L106) |
| Section 3, Gaussian Fourier expansion and the block sum. amp_sq | [`Osc.amp_sq`](../lean/CirculantEntropy/Fourier.lean#L119) |
| Section 3, Gaussian Fourier expansion and the block sum. osc_sum | [`Osc.osc_sum`](../lean/CirculantEntropy/Fourier.lean#L131) |
| Section 3, Gaussian Fourier expansion and the block sum. osc_upper | [`Osc.osc_upper`](../lean/CirculantEntropy/Fourier.lean#L143) |
| Section 3, pairs of box points with prescribed difference. mem_box | [`Osc.mem_box`](../lean/CirculantEntropy/Fourier.lean#L159) |
| Section 3, pairs of box points with prescribed difference. box_card | [`Osc.box_card`](../lean/CirculantEntropy/Fourier.lean#L161) |
| Section 3, pairs of box points with prescribed difference. diff_card | [`Osc.diff_card`](../lean/CirculantEntropy/Fourier.lean#L164) |
| Section 3, pairs of box points with prescribed difference. one_card | [`Osc.one_card`](../lean/CirculantEntropy/Fourier.lean#L182) |
| Section 3, pairs of box points with prescribed difference. diff_upper | [`Osc.diff_upper`](../lean/CirculantEntropy/Fourier.lean#L195) |
| Section 3, pairs of box points with prescribed difference. pair_expansion | [`Osc.pair_expansion`](../lean/CirculantEntropy/Fourier.lean#L200) |
| Section 3, uniform estimate for one group. collision | [`Osc.collision`](../lean/CirculantEntropy/Fourier.lean#L221) |
| Section 3, uniform estimate for one group. centre_rho | [`Osc.centre_rho`](../lean/CirculantEntropy/Fourier.lean#L238) |
| Section 3, uniform estimate for one group. base_bound | [`Osc.base_bound`](../lean/CirculantEntropy/Fourier.lean#L252) |
| Section 3, uniform estimate for one group. num_bound | [`Osc.num_bound`](../lean/CirculantEntropy/Fourier.lean#L274) |
| Section 3, uniform estimate for one group. group_bound | [`Osc.group_bound`](../lean/CirculantEntropy/Fourier.lean#L285) |
| Section 3, torus orthogonality and projection. one_orth | [`Osc.one_orth`](../lean/CirculantEntropy/Fourier.lean#L298) |
| Section 3, torus orthogonality and projection. orth | [`Osc.orth`](../lean/CirculantEntropy/Fourier.lean#L312) |
| Section 3, torus orthogonality and projection. dot_diff | [`Osc.dot_diff`](../lean/CirculantEntropy/Fourier.lean#L323) |
| Section 3, torus orthogonality and projection. chi_integrable | [`Osc.chi_integrable`](../lean/CirculantEntropy/Fourier.lean#L325) |
| Section 3, torus orthogonality and projection. orth_re | [`Osc.orth_re`](../lean/CirculantEntropy/Fourier.lean#L328) |
| Section 3, torus orthogonality and projection. full_energy | [`Osc.full_energy`](../lean/CirculantEntropy/Fourier.lean#L335) |
| Section 3, torus orthogonality and projection. project | [`Osc.project`](../lean/CirculantEntropy/Fourier.lean#L345) |
| Section 3, independent bits and the six-bit encoding. piece_ct | [`Osc.piece_ct`](../lean/CirculantEntropy/Fourier.lean#L363) |
| Section 3, independent bits and the six-bit encoding. piece_nn | [`Osc.piece_nn`](../lean/CirculantEntropy/Fourier.lean#L364) |
| Section 3, independent bits and the six-bit encoding. piece_le | [`Osc.piece_le`](../lean/CirculantEntropy/Fourier.lean#L365) |
| Section 3, independent bits and the six-bit encoding. factor | [`Osc.factor`](../lean/CirculantEntropy/Fourier.lean#L372) |
| Section 3, independent bits and the six-bit encoding. code_eq | [`Osc.code_eq`](../lean/CirculantEntropy/Fourier.lean#L383) |
| Section 3, independent bits and the six-bit encoding. code_range | [`Osc.code_range`](../lean/CirculantEntropy/Fourier.lean#L388) |
| Section 3, independent bits and the six-bit encoding. code_inj | [`Osc.code_inj`](../lean/CirculantEntropy/Fourier.lean#L396) |
| Section 3, independent bits and the six-bit encoding. encode_val | [`Osc.encode_val`](../lean/CirculantEntropy/Fourier.lean#L416) |
| Section 3, independent bits and the six-bit encoding. encode_inj | [`Osc.encode_inj`](../lean/CirculantEntropy/Fourier.lean#L420) |
| Section 3, independent bits and the six-bit encoding. wd_card | [`Osc.wd_card`](../lean/CirculantEntropy/Fourier.lean#L424) |
| Section 3, independent bits and the six-bit encoding. cover | [`Osc.cover`](../lean/CirculantEntropy/Fourier.lean#L426) |
| Section 3, averaging a group of bits. block_bound | [`Osc.block_bound`](../lean/CirculantEntropy/Fourier.lean#L433) |
| Section 3, averaging a group of bits. patch_hit | [`Osc.patch_hit`](../lean/CirculantEntropy/Fourier.lean#L461) |
| Section 3, averaging a group of bits. patch_sum | [`Osc.patch_sum`](../lean/CirculantEntropy/Fourier.lean#L466) |
| Section 3, averaging a group of bits. patch_diff | [`Osc.patch_diff`](../lean/CirculantEntropy/Fourier.lean#L484) |
| Section 3, averaging a group of bits. patch_lin | [`Osc.patch_lin`](../lean/CirculantEntropy/Fourier.lean#L495) |
| Section 3, averaging a group of bits. contract | [`Osc.contract`](../lean/CirculantEntropy/Fourier.lean#L504) |
| Section 3, iteration over the disjoint groups. cross_eq | [`Osc.cross_eq`](../lean/CirculantEntropy/Fourier.lean#L543) |
| Section 3, iteration over the disjoint groups. once | [`Osc.once`](../lean/CirculantEntropy/Fourier.lean#L562) |
| Section 3, iteration over the disjoint groups. contraction_le | [`Osc.contraction_le`](../lean/CirculantEntropy/Fourier.lean#L577) |
| Section 3, iteration over the disjoint groups. many | [`Osc.many`](../lean/CirculantEntropy/Fourier.lean#L584) |
| Section 3, injective choices of input indices. idx_window | [`Osc.idx_window`](../lean/CirculantEntropy/Fourier.lean#L619) |
| Section 3, injective choices of input indices. idx_lt | [`Osc.idx_lt`](../lean/CirculantEntropy/Fourier.lean#L624) |
| Section 3, injective choices of input indices. window_eq | [`Osc.window_eq`](../lean/CirculantEntropy/Fourier.lean#L628) |
| Section 3, injective choices of input indices. idx_inj | [`Osc.idx_inj`](../lean/CirculantEntropy/Fourier.lean#L635) |
| Section 3, injective choices of input indices. shift_eq | [`Osc.shift_eq`](../lean/CirculantEntropy/Fourier.lean#L643) |
| Section 3, injective choices of input indices. orig_lt | [`Osc.orig_lt`](../lean/CirculantEntropy/Fourier.lean#L654) |
| Section 3, injective choices of input indices. xo_lt | [`Osc.xo_lt`](../lean/CirculantEntropy/Fourier.lean#L662) |
| Section 3, injective choices of input indices. vo_lt | [`Osc.vo_lt`](../lean/CirculantEntropy/Fourier.lean#L666) |
| Section 3, injective choices of input indices. xo_inj | [`Osc.xo_inj`](../lean/CirculantEntropy/Fourier.lean#L672) |
| Section 3, injective choices of input indices. vo_inj | [`Osc.vo_inj`](../lean/CirculantEntropy/Fourier.lean#L684) |
| Section 3, injective choices of input indices. X_inj | [`Osc.X_inj`](../lean/CirculantEntropy/Fourier.lean#L703) |
| Section 3, injective choices of input indices. Vp_inj | [`Osc.Vp_inj`](../lean/CirculantEntropy/Fourier.lean#L714) |
| Section 3, within-group and cross-group coefficients. offset | [`Osc.offset`](../lean/CirculantEntropy/Fourier.lean#L723) |
| Section 3, within-group and cross-group coefficients. w_ct | [`Osc.w_ct`](../lean/CirculantEntropy/Fourier.lean#L739) |
| Section 3, within-group and cross-group coefficients. w_same | [`Osc.w_same`](../lean/CirculantEntropy/Fourier.lean#L747) |
| Section 3, within-group and cross-group coefficients. w_later | [`Osc.w_later`](../lean/CirculantEntropy/Fourier.lean#L766) |
| Section 3, within-group and cross-group coefficients. good | [`Osc.good`](../lean/CirculantEntropy/Fourier.lean#L784) |
| Sections 3 and 5, average of the projection energy. contraction_ct | [`Osc.contraction_ct`](../lean/CirculantEntropy/Fourier.lean#L789) |
| Sections 3 and 5, average of the projection energy. averaged | [`Osc.averaged`](../lean/CirculantEntropy/Fourier.lean#L800) |
| Sections 3 and 5, average of the projection energy. proj_eq | [`Osc.proj_eq`](../lean/CirculantEntropy/Fourier.lean#L808) |
| Sections 3 and 5, average of the projection energy. proj_dot | [`Osc.proj_dot`](../lean/CirculantEntropy/Fourier.lean#L816) |
| Sections 3 and 5, average of the projection energy. proj_energy | [`Osc.proj_energy`](../lean/CirculantEntropy/Fourier.lean#L847) |
| Sections 3 and 5, average of the projection energy. proj_integrable | [`Osc.proj_integrable`](../lean/CirculantEntropy/Fourier.lean#L853) |
| Sections 3 and 5. Collision count via a projection, conditional on equality of outputs implying equality of projections | [`Osc.pair_bound`](../lean/CirculantEntropy/Fourier.lean#L864) |
| Section 4, trace and Gaussian weights. trace_basis | [`SmallMass.trace_basis`](../lean/CirculantEntropy/Gaussian.lean#L37) |
| Section 4, trace and Gaussian weights. trace_cont | [`SmallMass.trace_cont`](../lean/CirculantEntropy/Gaussian.lean#L40) |
| Section 4, trace and Gaussian weights. tr | [`SmallMass.Nice.tr`](../lean/CirculantEntropy/Gaussian.lean#L50) |
| Section 4, trace and Gaussian weights. nice_closed | [`SmallMass.nice_closed`](../lean/CirculantEntropy/Gaussian.lean#L52) |
| Section 4, trace and Gaussian weights. cs | [`SmallMass.Nice.cs`](../lean/CirculantEntropy/Gaussian.lean#L65) |
| Section 4, trace and Gaussian weights. norm | [`SmallMass.Nice.norm`](../lean/CirculantEntropy/Gaussian.lean#L84) |
| Section 4, trace and Gaussian weights. quad_le | [`SmallMass.Nice.quad_le`](../lean/CirculantEntropy/Gaussian.lean#L96) |
| Section 4, trace and Gaussian weights. wt_nn | [`SmallMass.wt_nn`](../lean/CirculantEntropy/Gaussian.lean#L104) |
| Section 4, trace and Gaussian weights. wt_le | [`SmallMass.wt_le`](../lean/CirculantEntropy/Gaussian.lean#L106) |
| Section 4, trace and Gaussian weights. wt_one | [`SmallMass.wt_one`](../lean/CirculantEntropy/Gaussian.lean#L109) |
| Section 4, trace and Gaussian weights. wt_eq | [`SmallMass.Nice.wt_eq`](../lean/CirculantEntropy/Gaussian.lean#L111) |
| Section 4, trace and Gaussian weights. wt0 | [`SmallMass.Nice.wt0`](../lean/CirculantEntropy/Gaussian.lean#L124) |
| Section 4, semicontinuity and the maximum. repr | [`SmallMass.Nice.repr`](../lean/CirculantEntropy/Gaussian.lean#L126) |
| Section 4, semicontinuity and the maximum. wt_shift | [`SmallMass.Nice.wt_shift`](../lean/CirculantEntropy/Gaussian.lean#L141) |
| Section 4, semicontinuity and the maximum. term_semict | [`SmallMass.term_semict`](../lean/CirculantEntropy/Gaussian.lean#L157) |
| Section 4, semicontinuity and the maximum. pointing | [`SmallMass.pointing`](../lean/CirculantEntropy/Gaussian.lean#L172) |
| Section 4, semicontinuity and the maximum. term_le | [`SmallMass.Nice.term_le`](../lean/CirculantEntropy/Gaussian.lean#L180) |
| Section 4, semicontinuity and the maximum. term_nn | [`SmallMass.term_nn`](../lean/CirculantEntropy/Gaussian.lean#L189) |
| Section 4, semicontinuity and the maximum. score_eq | [`SmallMass.score_eq`](../lean/CirculantEntropy/Gaussian.lean#L198) |
| Section 4, semicontinuity and the maximum. coarse | [`SmallMass.Nice.coarse`](../lean/CirculantEntropy/Gaussian.lean#L201) |
| Section 4, semicontinuity and the maximum. sum | [`SmallMass.decays.sum`](../lean/CirculantEntropy/Gaussian.lean#L206) |
| Section 4, semicontinuity and the maximum. wt | [`SmallMass.decays.wt`](../lean/CirculantEntropy/Gaussian.lean#L209) |
| Section 4, semicontinuity and the maximum. pos | [`SmallMass.decays.pos`](../lean/CirculantEntropy/Gaussian.lean#L213) |
| Section 4, semicontinuity and the maximum. score_upper | [`SmallMass.score_upper`](../lean/CirculantEntropy/Gaussian.lean#L218) |
| Section 4, semicontinuity and the maximum. score_max | [`SmallMass.score_max`](../lean/CirculantEntropy/Gaussian.lean#L254) |
| Section 4, tilted Gaussian sums. light_nn | [`SmallMass.light_nn`](../lean/CirculantEntropy/Gaussian.lean#L284) |
| Section 4, tilted Gaussian sums. tilt_nn | [`SmallMass.tilt_nn`](../lean/CirculantEntropy/Gaussian.lean#L287) |
| Section 4, tilted Gaussian sums. light_sq | [`SmallMass.light_sq`](../lean/CirculantEntropy/Gaussian.lean#L290) |
| Section 4, tilted Gaussian sums. moment_zero | [`SmallMass.moment_zero`](../lean/CirculantEntropy/Gaussian.lean#L293) |
| Section 4, tilted Gaussian sums. light_bound | [`SmallMass.Nice.light_bound`](../lean/CirculantEntropy/Gaussian.lean#L295) |
| Section 4, tilted Gaussian sums. light | [`SmallMass.decays.light`](../lean/CirculantEntropy/Gaussian.lean#L311) |
| Section 4, tilted Gaussian sums. tilt | [`SmallMass.decays.tilt`](../lean/CirculantEntropy/Gaussian.lean#L316) |
| Section 4, tilted Gaussian sums. zero_out | [`SmallMass.Nice.zero_out`](../lean/CirculantEntropy/Gaussian.lean#L325) |
| Section 4, parity classes and the inequality for translates. parallelogram | [`SmallMass.Nice.parallelogram`](../lean/CirculantEntropy/Gaussian.lean#L328) |
| Section 4, parity classes and the inequality for translates. double | [`SmallMass.Nice.double`](../lean/CirculantEntropy/Gaussian.lean#L351) |
| Section 4, parity classes and the inequality for translates. parity_equal | [`SmallMass.parity_equal`](../lean/CirculantEntropy/Gaussian.lean#L364) |
| Section 4, parity classes and the inequality for translates. parity_sol | [`SmallMass.parity_sol`](../lean/CirculantEntropy/Gaussian.lean#L367) |
| Section 4, parity classes and the inequality for translates. strip_nn | [`SmallMass.strip_nn`](../lean/CirculantEntropy/Gaussian.lean#L377) |
| Section 4, parity classes and the inequality for translates. strip | [`SmallMass.decays.strip`](../lean/CirculantEntropy/Gaussian.lean#L379) |
| Section 4, parity classes and the inequality for translates. parity_product | [`SmallMass.parity_product`](../lean/CirculantEntropy/Gaussian.lean#L384) |
| Section 4, parity classes and the inequality for translates. moment_pair | [`SmallMass.moment_pair`](../lean/CirculantEntropy/Gaussian.lean#L410) |
| Section 4, parity classes and the inequality for translates. moment_pow | [`SmallMass.moment_pow`](../lean/CirculantEntropy/Gaussian.lean#L420) |
| Section 4, parity classes and the inequality for translates. moment_pos | [`SmallMass.moment_pos`](../lean/CirculantEntropy/Gaussian.lean#L431) |
| Section 4, iteration and symmetry of moments. boosted | [`SmallMass.boosted`](../lean/CirculantEntropy/Gaussian.lean#L437) |
| Section 4, iteration and symmetry of moments. wt_neg | [`SmallMass.Nice.wt_neg`](../lean/CirculantEntropy/Gaussian.lean#L486) |
| Section 4, iteration and symmetry of moments. wt_rot | [`SmallMass.Nice.wt_rot`](../lean/CirculantEntropy/Gaussian.lean#L495) |
| Section 4, iteration and symmetry of moments. moment_neg | [`SmallMass.moment_neg`](../lean/CirculantEntropy/Gaussian.lean#L509) |
| Section 4, iteration and symmetry of moments. moment_rot | [`SmallMass.moment_rot`](../lean/CirculantEntropy/Gaussian.lean#L515) |
| Section 4, second moment bound and invariant perturbation. variance_le | [`SmallMass.variance_le`](../lean/CirculantEntropy/Gaussian.lean#L531) |
| Section 4, second moment bound and invariant perturbation. var_bound | [`SmallMass.decays.var_bound`](../lean/CirculantEntropy/Gaussian.lean#L546) |
| Section 4, second moment bound and invariant perturbation. comm_pow | [`SmallMass.Nice.comm_pow`](../lean/CirculantEntropy/Gaussian.lean#L562) |
| Section 4, second moment bound and invariant perturbation. move_apply | [`SmallMass.move_apply`](../lean/CirculantEntropy/Gaussian.lean#L571) |
| Section 4, second moment bound and invariant perturbation. move_comm | [`SmallMass.Nice.move_comm`](../lean/CirculantEntropy/Gaussian.lean#L575) |
| Section 4, second moment bound and invariant perturbation. move_symm | [`SmallMass.move_symm`](../lean/CirculantEntropy/Gaussian.lean#L592) |
| Section 4, second moment bound and invariant perturbation. move_inner | [`SmallMass.move_inner`](../lean/CirculantEntropy/Gaussian.lean#L599) |
| Section 4, second moment bound and invariant perturbation. trace_move | [`SmallMass.trace_move`](../lean/CirculantEntropy/Gaussian.lean#L604) |
| Section 4, second moment bound and invariant perturbation. rate_pos | [`SmallMass.rate_pos`](../lean/CirculantEntropy/Gaussian.lean#L616) |
| Section 4, second moment bound and invariant perturbation. move_bound | [`SmallMass.move_bound`](../lean/CirculantEntropy/Gaussian.lean#L619) |
| Section 4, one-sided variation at a maximum. shrunk | [`SmallMass.Nice.shrunk`](../lean/CirculantEntropy/Gaussian.lean#L629) |
| Section 4, one-sided variation at a maximum. shrink_est | [`SmallMass.shrink_est`](../lean/CirculantEntropy/Gaussian.lean#L646) |
| Section 4, one-sided variation at a maximum. shrink_lower | [`SmallMass.shrink_lower`](../lean/CirculantEntropy/Gaussian.lean#L666) |
| Section 4, one-sided variation at a maximum. diff | [`SmallMass.decays.diff`](../lean/CirculantEntropy/Gaussian.lean#L686) |
| Section 4, one-sided variation at a maximum. total_lower | [`SmallMass.total_lower`](../lean/CirculantEntropy/Gaussian.lean#L690) |
| Section 4, one-sided variation at a maximum. scalar_test | [`SmallMass.scalar_test`](../lean/CirculantEntropy/Gaussian.lean#L705) |
| Section 4, one-sided variation at a maximum. opt_tilt | [`SmallMass.opt_tilt`](../lean/CirculantEntropy/Gaussian.lean#L727) |
| Section 4, translated sums on an invariant subspace. lump_eq | [`SmallMass.lump_eq`](../lean/CirculantEntropy/Gaussian.lean#L751) |
| Section 4, translated sums on an invariant subspace. lump_sum | [`SmallMass.lump_sum`](../lean/CirculantEntropy/Gaussian.lean#L756) |
| Section 4, translated sums on an invariant subspace. lump_invar | [`SmallMass.lump_invar`](../lean/CirculantEntropy/Gaussian.lean#L762) |
| Section 4, translated sums on an invariant subspace. lump_point | [`SmallMass.lump_point`](../lean/CirculantEntropy/Gaussian.lean#L770) |
| Section 4, translated sums on an invariant subspace. thick_of | [`SmallMass.thick_of`](../lean/CirculantEntropy/Gaussian.lean#L787) |
| Section 4, translated sums on an invariant subspace. normal_nice | [`SmallMass.normal_nice`](../lean/CirculantEntropy/Gaussian.lean#L819) |
| Section 4, translated sums on an invariant subspace. trace_normal | [`SmallMass.trace_normal`](../lean/CirculantEntropy/Gaussian.lean#L826) |
| Section 4, translated sums on an invariant subspace. wt_normal | [`SmallMass.wt_normal`](../lean/CirculantEntropy/Gaussian.lean#L830) |
| Section 4, translated sums on an invariant subspace. mass | [`SmallMass.decays.mass`](../lean/CirculantEntropy/Gaussian.lean#L838) |
| Section 4. Large Gaussian mass implies a uniform lower bound on translated finite sums in an invariant subspace | [`SmallMass.reverse`](../lean/CirculantEntropy/Gaussian.lean#L842) |
| Section 5, ideal norms and prime factors. cost_nn | [`CountIdeals.cost_nn`](../lean/CirculantEntropy/Ideals.lean#L16) |
| Section 5, ideal norms and prime factors. norm_pos | [`CountIdeals.norm_pos`](../lean/CirculantEntropy/Ideals.lean#L17) |
| Section 5, ideal norms and prime factors. big | [`CountIdeals.big`](../lean/CirculantEntropy/Ideals.lean#L19) |
| Section 5, ideal norms and prime factors. cost_small | [`CountIdeals.cost_small`](../lean/CirculantEntropy/Ideals.lean#L23) |
| Section 5, ideal norms and prime factors. cost_mul | [`CountIdeals.cost_mul`](../lean/CirculantEntropy/Ideals.lean#L29) |
| Section 5, ideal norms and prime factors. prime_card | [`CountIdeals.prime_card`](../lean/CirculantEntropy/Ideals.lean#L32) |
| Section 5, ideal norms and prime factors. prime_cost | [`CountIdeals.prime_cost`](../lean/CirculantEntropy/Ideals.lean#L43) |
| Section 5, finite sums over nonzero integral ideals. factor_bound | [`CountIdeals.factor_bound`](../lean/CirculantEntropy/Ideals.lean#L74) |
| Section 5. Finite inverse cube norm sum bounded by the exponential of twice the rank | [`CountIdeals.bound`](../lean/CirculantEntropy/Ideals.lean#L121) |
| Section 5, upper bound on denominator classes. finite_q | [`CountIdeals.finite_q`](../lean/CirculantEntropy/Ideals.lean#L137) |
| Section 5, upper bound on denominator classes. rep_mk | [`CountIdeals.rep_mk`](../lean/CirculantEntropy/Ideals.lean#L142) |
| Section 5, upper bound on denominator classes. rep_sep | [`CountIdeals.rep_sep`](../lean/CirculantEntropy/Ideals.lean#L145) |
| Section 5, upper bound on denominator classes. denom_count | [`CountIdeals.denom_count`](../lean/CirculantEntropy/Ideals.lean#L148) |
| Corollary 7.1, indices and consistency of the Toeplitz blocks. consistent | [`BinaryToeplitz.Online.consistent`](../lean/CirculantEntropy/Online.lean#L14) |
| Corollary 7.1, indices and consistency of the Toeplitz blocks. position_bounds | [`BinaryToeplitz.Online.position_bounds`](../lean/CirculantEntropy/Online.lean#L22) |
| Corollary 7.1, indices and consistency of the Toeplitz blocks. same_entry | [`BinaryToeplitz.Online.same_entry`](../lean/CirculantEntropy/Online.lean#L29) |
| Corollary 7.1, a common vector under fit and separation. common | [`BinaryToeplitz.Online.common`](../lean/CirculantEntropy/Online.lean#L45) |
| Corollary 7.1, Step 1. One binary vector realizing high-entropy blocks at all prescribed separated scales | [`BinaryToeplitz.Online.simultaneous`](../lean/CirculantEntropy/Online.lean#L63) |
| Section 5, cube integrals and periodization. coord_val | [`Pack.coord_val`](../lean/CirculantEntropy/Packing.lean#L23) |
| Section 5, cube integrals and periodization. coord_inj | [`Pack.coord_inj`](../lean/CirculantEntropy/Packing.lean#L25) |
| Section 5, cube integrals and periodization. cube_sub | [`Pack.cube_sub`](../lean/CirculantEntropy/Packing.lean#L32) |
| Section 5, cube integrals and periodization. cube_meas | [`Pack.cube_meas`](../lean/CirculantEntropy/Packing.lean#L36) |
| Section 5, cube integrals and periodization. cube_vol | [`Pack.cube_vol`](../lean/CirculantEntropy/Packing.lean#L37) |
| Section 5, cube integrals and periodization. cube_const | [`Pack.cube_const`](../lean/CirculantEntropy/Packing.lean#L40) |
| Section 5, cube integrals and periodization. cube_int | [`Pack.cube_int`](../lean/CirculantEntropy/Packing.lean#L42) |
| Section 5, cube integrals and periodization. separate | [`Pack.separate`](../lean/CirculantEntropy/Packing.lean#L47) |
| Section 5, cube integrals and periodization. integral_pieces | [`Pack.integral_pieces`](../lean/CirculantEntropy/Packing.lean#L60) |
| Section 5, cube integrals and periodization. compact_sums | [`Pack.compact_sums`](../lean/CirculantEntropy/Packing.lean#L86) |
| Section 5, cube integrals and periodization. periodic_lower | [`Pack.periodic_lower`](../lean/CirculantEntropy/Packing.lean#L100) |
| Section 5, change of variables for Gaussian integrals. gauss_nn | [`Pack.gauss_nn`](../lean/CirculantEntropy/Packing.lean#L119) |
| Section 5, change of variables for Gaussian integrals. gauss_ct | [`Pack.gauss_ct`](../lean/CirculantEntropy/Packing.lean#L120) |
| Section 5, change of variables for Gaussian integrals. gauss_prod | [`Pack.gauss_prod`](../lean/CirculantEntropy/Packing.lean#L121) |
| Section 5, change of variables for Gaussian integrals. gauss_int | [`Pack.gauss_int`](../lean/CirculantEntropy/Packing.lean#L125) |
| Section 5, change of variables for Gaussian integrals. integral_gauss | [`Pack.integral_gauss`](../lean/CirculantEntropy/Packing.lean#L132) |
| Section 5, change of variables for Gaussian integrals. unit_det | [`Pack.unit_det`](../lean/CirculantEntropy/Packing.lean#L139) |
| Section 5, change of variables for Gaussian integrals. integral_comp | [`Pack.integral_comp`](../lean/CirculantEntropy/Packing.lean#L145) |
| Section 5, change of variables for Gaussian integrals. sum_pi | [`Pack.sum_pi`](../lean/CirculantEntropy/Packing.lean#L149) |
| Section 5, change of variables for Gaussian integrals. geom_sum | [`Pack.geom_sum`](../lean/CirculantEntropy/Packing.lean#L164) |
| Section 5, the lattice in paired coordinates. lat_val | [`Pack.lat_val`](../lean/CirculantEntropy/Packing.lean#L172) |
| Section 5, the lattice in paired coordinates. lat_inj | [`Pack.lat_inj`](../lean/CirculantEntropy/Packing.lean#L174) |
| Section 5, the lattice in paired coordinates. lat_decay | [`Pack.lat_decay`](../lean/CirculantEntropy/Packing.lean#L177) |
| Section 5, the lattice in paired coordinates. fst_pair | [`Pack.fst_pair`](../lean/CirculantEntropy/Packing.lean#L203) |
| Section 5, the lattice in paired coordinates. snd_pair | [`Pack.snd_pair`](../lean/CirculantEntropy/Packing.lean#L205) |
| Section 5, the lattice in paired coordinates. pair_eta | [`Pack.pair_eta`](../lean/CirculantEntropy/Packing.lean#L207) |
| Section 5, the lattice in paired coordinates. block_det | [`Pack.block_det`](../lean/CirculantEntropy/Packing.lean#L223) |
| Section 5, the lattice in paired coordinates. embed_bump | [`Pack.embed_bump`](../lean/CirculantEntropy/Packing.lean#L242) |
| Section 5, the lattice in paired coordinates. embed_pair | [`Pack.embed_pair`](../lean/CirculantEntropy/Packing.lean#L249) |
| Section 5, estimates on sections. kernel_int | [`Pack.kernel_int`](../lean/CirculantEntropy/Packing.lean#L258) |
| Section 5, estimates on sections. kernel_ct | [`Pack.kernel_ct`](../lean/CirculantEntropy/Packing.lean#L270) |
| Section 5, estimates on sections. kernel_nn | [`Pack.kernel_nn`](../lean/CirculantEntropy/Packing.lean#L272) |
| Section 5, estimates on sections. slice | [`Pack.slice`](../lean/CirculantEntropy/Packing.lean#L275) |
| Section 5, estimates on sections. coord_pair | [`Pack.coord_pair`](../lean/CirculantEntropy/Packing.lean#L316) |
| Section 5, estimates on sections. split_coord | [`Pack.split_coord`](../lean/CirculantEntropy/Packing.lean#L319) |
| Section 5, exclusion of full and vertical sections. not_full | [`Pack.not_full`](../lean/CirculantEntropy/Packing.lean#L323) |
| Section 5, exclusion of full and vertical sections. not_vertical | [`Pack.not_vertical`](../lean/CirculantEntropy/Packing.lean#L334) |
| Section 5, exclusion of full and vertical sections. nonzero_vec | [`Pack.nonzero_vec`](../lean/CirculantEntropy/Packing.lean#L351) |
| Section 5, a bound on the graph of a slope. graph_bound | [`Pack.graph_bound`](../lean/CirculantEntropy/Packing.lean#L360) |
| Section 1, strict size cutoff and the original range. exp_ten | [`Circulant.Conditional.exp_ten`](../lean/CirculantEntropy/PartialRows.lean#L21) |
| Section 1. The prescribed number of rows is less than n precisely from n = 22027 | [`Circulant.Conditional.cutoff`](../lean/CirculantEntropy/PartialRows.lean#L30) |
| Section 1, strict size cutoff and the original range. rows_pos | [`Circulant.Conditional.rows_pos`](../lean/CirculantEntropy/PartialRows.lean#L50) |
| Section 1, strict size cutoff and the original range. source | [`Circulant.Conditional.source`](../lean/CirculantEntropy/PartialRows.lean#L57) |
| Section 8, real embedding and entropy. entropy_injective | [`Circulant.Conditional.entropy_injective`](../lean/CirculantEntropy/RealProduct.lean#L22) |
| Sections 1 and 8. Real and integer products have the same entropy | [`Circulant.Conditional.real_agrees`](../lean/CirculantEntropy/RealProduct.lean#L37) |
| MathOverflow 176987. The real-product assertion for every n at least 22027 | [`Circulant.Conditional.real_bound`](../lean/CirculantEntropy/RealProduct.lean#L50) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. T_val | [`Negacyclic.T_val`](../lean/CirculantEntropy/SignedShift.lean#L22) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. T_sub | [`Negacyclic.T_sub`](../lean/CirculantEntropy/SignedShift.lean#L25) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. ev_mul | [`Negacyclic.ev_mul`](../lean/CirculantEntropy/SignedShift.lean#L34) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. half_neg | [`Negacyclic.half_neg`](../lean/CirculantEntropy/SignedShift.lean#L55) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. prim | [`Negacyclic.prim`](../lean/CirculantEntropy/SignedShift.lean#L63) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. root_pow | [`Negacyclic.root_pow`](../lean/CirculantEntropy/SignedShift.lean#L64) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. root_norm | [`Negacyclic.root_norm`](../lean/CirculantEntropy/SignedShift.lean#L66) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. root_nz | [`Negacyclic.root_nz`](../lean/CirculantEntropy/SignedShift.lean#L68) |
| Sections 3 and 5, multiplication modulo z^m+1 and roots. root_flip | [`Negacyclic.root_flip`](../lean/CirculantEntropy/SignedShift.lean#L70) |
| Section 5, orthogonality on pairs of roots. root_sum | [`Negacyclic.root_sum`](../lean/CirculantEntropy/SignedShift.lean#L77) |
| Section 5, orthogonality on pairs of roots. half_sum | [`Negacyclic.half_sum`](../lean/CirculantEntropy/SignedShift.lean#L93) |
| Section 5, orthogonality on pairs of roots. col_zero | [`Negacyclic.col_zero`](../lean/CirculantEntropy/SignedShift.lean#L109) |
| Section 5, orthogonality on pairs of roots. col_eq | [`Negacyclic.col_eq`](../lean/CirculantEntropy/SignedShift.lean#L118) |
| Section 5, orthogonality on pairs of roots. mat_re | [`Negacyclic.mat_re`](../lean/CirculantEntropy/SignedShift.lean#L139) |
| Section 5, orthogonality on pairs of roots. mat_im | [`Negacyclic.mat_im`](../lean/CirculantEntropy/SignedShift.lean#L142) |
| Section 5, orthogonality on pairs of roots. lpos | [`Negacyclic.lpos`](../lean/CirculantEntropy/SignedShift.lean#L145) |
| Section 5, orthogonality on pairs of roots. ortho | [`Negacyclic.ortho`](../lean/CirculantEntropy/SignedShift.lean#L146) |
| Section 5, coordinate transformation and isometry. F_det | [`Negacyclic.F_det`](../lean/CirculantEntropy/SignedShift.lean#L159) |
| Section 5, coordinate transformation and isometry. F_sqn | [`Negacyclic.F_sqn`](../lean/CirculantEntropy/SignedShift.lean#L165) |
| Section 5, coordinate transformation and isometry. F_re | [`Negacyclic.F_re`](../lean/CirculantEntropy/SignedShift.lean#L171) |
| Section 5, coordinate transformation and isometry. F_im | [`Negacyclic.F_im`](../lean/CirculantEntropy/SignedShift.lean#L177) |
| Section 5, coordinate transformation and isometry. ev_ext | [`Negacyclic.ev_ext`](../lean/CirculantEntropy/SignedShift.lean#L184) |
| Section 5, coordinate transformation and isometry. F_pair | [`Negacyclic.F_pair`](../lean/CirculantEntropy/SignedShift.lean#L196) |
| Section 5, coordinate transformation and isometry. parseval | [`Negacyclic.parseval`](../lean/CirculantEntropy/SignedShift.lean#L201) |
| Section 5, multiplication and its spectral bound. T_comm | [`Negacyclic.T_comm`](../lean/CirculantEntropy/SignedShift.lean#L206) |
| Section 5, multiplication and its spectral bound. T_assoc | [`Negacyclic.T_assoc`](../lean/CirculantEntropy/SignedShift.lean#L210) |
| Section 5, multiplication and its spectral bound. spec_lower | [`Negacyclic.spec_lower`](../lean/CirculantEntropy/SignedShift.lean#L214) |
| Section 5, separated real integrals and a majorant for the fourth power. rad_pos | [`Negacyclic.rad_pos`](../lean/CirculantEntropy/SignedShift.lean#L230) |
| Section 5, separated real integrals and a majorant for the fourth power. sep_ct | [`Negacyclic.sep_ct`](../lean/CirculantEntropy/SignedShift.lean#L233) |
| Section 5, separated real integrals and a majorant for the fourth power. sep_int | [`Negacyclic.sep_int`](../lean/CirculantEntropy/SignedShift.lean#L235) |
| Section 5, separated real integrals and a majorant for the fourth power. sep_eval | [`Negacyclic.sep_eval`](../lean/CirculantEntropy/SignedShift.lean#L240) |
| Section 5, separated real integrals and a majorant for the fourth power. boundJ | [`Negacyclic.boundJ`](../lean/CirculantEntropy/SignedShift.lean#L250) |
| Section 5, separated real integrals and a majorant for the fourth power. tail_pos | [`Negacyclic.tail_pos`](../lean/CirculantEntropy/SignedShift.lean#L271) |
| Section 5, separated real integrals and a majorant for the fourth power. tail_ct | [`Negacyclic.tail_ct`](../lean/CirculantEntropy/SignedShift.lean#L272) |
| Section 5, separated real integrals and a majorant for the fourth power. rad_le | [`Negacyclic.rad_le`](../lean/CirculantEntropy/SignedShift.lean#L273) |
| Section 5, separated real integrals and a majorant for the fourth power. tail_int | [`Negacyclic.tail_int`](../lean/CirculantEntropy/SignedShift.lean#L280) |
| Section 5, separated real integrals and a majorant for the fourth power. tail_upper | [`Negacyclic.tail_upper`](../lean/CirculantEntropy/SignedShift.lean#L286) |
| Section 5, separated real integrals and a majorant for the fourth power. env_ct | [`Negacyclic.env_ct`](../lean/CirculantEntropy/SignedShift.lean#L305) |
| Section 5, separated real integrals and a majorant for the fourth power. env_nn | [`Negacyclic.env_nn`](../lean/CirculantEntropy/SignedShift.lean#L309) |
| Section 5, separated real integrals and a majorant for the fourth power. env_J | [`Negacyclic.env_J`](../lean/CirculantEntropy/SignedShift.lean#L310) |
| Section 5, separated real integrals and a majorant for the fourth power. env_int | [`Negacyclic.env_int`](../lean/CirculantEntropy/SignedShift.lean#L317) |
| Equation (1.1). Change of summation index from the matrix product | [`Circulant.Conditional.correlation`](../lean/CirculantEntropy/SourceComparison.lean#L19) |
| Section 8. The unused existential in the catalogue is equivalent to no size threshold beyond two | [`Circulant.Conditional.catalogue_iff_all`](../lean/CirculantEntropy/SourceComparison.lean#L28) |
| Section 8. An answer to the catalogue suffices for the eventual real-product assertion | [`Circulant.Conditional.original_of_catalogue`](../lean/CirculantEntropy/SourceComparison.lean#L38) |
| MathOverflow 176987. Eventual bound with 0 < s < n, first rows and real products | [`Circulant.Conditional.original`](../lean/CirculantEntropy/SourceComparison.lean#L42) |
| Clifford, Jalsenius and Sach, Conjecture 1. One pair of positive constants for every positive height | [`BinaryToeplitz.cjs`](../lean/CirculantEntropy/SourceComparison.lean#L51) |
| Section 7. Exact width at a power of two | [`BinaryToeplitz.width_pow`](../lean/CirculantEntropy/SourceComparison.lean#L61) |
| Section 7. A Toeplitz matrix of height 2^e and width e times 2^e | [`BinaryToeplitz.power_matrix`](../lean/CirculantEntropy/SourceComparison.lean#L67) |
| Section 8, entropy retained by the first row. first_injective | [`Circulant.Conditional.first_injective`](../lean/CirculantEntropy/SourceComparison.lean#L81) |
| Section 8. Entropy of a uniform string | [`Circulant.Conditional.entropy_bits`](../lean/CirculantEntropy/SourceComparison.lean#L90) |
| Section 8. Entropy of a nonempty prefix of the random circulant | [`Circulant.Conditional.entropy_matrix`](../lean/CirculantEntropy/SourceComparison.lean#L95) |
| Section 7, entropy of consecutive blocks. pair_le | [`BinaryToeplitz.pair_le`](../lean/CirculantEntropy/Toeplitz.lean#L33) |
| Section 7, entropy of consecutive blocks. prefix_le | [`BinaryToeplitz.prefix_le`](../lean/CirculantEntropy/Toeplitz.lean#L69) |
| Section 7, entropy of consecutive blocks. split_le | [`BinaryToeplitz.split_le`](../lean/CirculantEntropy/Toeplitz.lean#L78) |
| Section 7, entropy of consecutive blocks. many_le | [`BinaryToeplitz.many_le`](../lean/CirculantEntropy/Toeplitz.lean#L93) |
| Theorem 1.2, size inequalities. sizes | [`BinaryToeplitz.sizes`](../lean/CirculantEntropy/Toeplitz.lean#L112) |
| Section 7, Toeplitz diagonals and cyclic shifts. mod_shift | [`BinaryToeplitz.mod_shift`](../lean/CirculantEntropy/Toeplitz.lean#L162) |
| Section 7, Toeplitz diagonals and cyclic shifts. diagonals | [`BinaryToeplitz.diagonals`](../lean/CirculantEntropy/Toeplitz.lean#L171) |
| Section 7, Toeplitz diagonals and cyclic shifts. selected_block | [`BinaryToeplitz.selected_block`](../lean/CirculantEntropy/Toeplitz.lean#L187) |
| Section 7, Toeplitz diagonals and cyclic shifts. rotate_twice | [`BinaryToeplitz.rotate_twice`](../lean/CirculantEntropy/Toeplitz.lean#L205) |
| Section 7, Toeplitz diagonals and cyclic shifts. stationary | [`BinaryToeplitz.stationary`](../lean/CirculantEntropy/Toeplitz.lean#L216) |
| Theorem 1.2, first-row average and existence. projected | [`BinaryToeplitz.projected`](../lean/CirculantEntropy/Toeplitz.lean#L228) |
| Theorem 1.2, first-row average and existence. long_average | [`BinaryToeplitz.long_average`](../lean/CirculantEntropy/Toeplitz.lean#L235) |
| Theorem 1.2. Average over the first row | [`BinaryToeplitz.average`](../lean/CirculantEntropy/Toeplitz.lean#L250) |
| Theorem 1.2. Choice of a first row at least as good as the bound on the mean | [`BinaryToeplitz.fixed_row`](../lean/CirculantEntropy/Toeplitz.lean#L260) |
| Section 7, explicit constants and all heights. conjecture_one | [`BinaryToeplitz.conjecture_one`](../lean/CirculantEntropy/Toeplitz.lean#L275) |
| Section 7. Matrix bound for every natural height, with zero width at heights zero and one | [`BinaryToeplitz.all_heights`](../lean/CirculantEntropy/Toeplitz.lean#L288) |
| Section 8, two-bit example and exact fibre computation. period_two | [`Circulant.Conditional.Example.period_two`](../lean/CirculantEntropy/TwoBits.lean#L16) |
| Section 8, two-bit example and exact fibre computation. count_eq | [`Circulant.Conditional.Example.count_eq`](../lean/CirculantEntropy/TwoBits.lean#L24) |
| Section 8, two-bit example and exact fibre computation. tally | [`Circulant.Conditional.Example.tally`](../lean/CirculantEntropy/TwoBits.lean#L28) |
| Section 8, two-bit example and exact fibre computation. collision | [`Circulant.Conditional.Example.collision`](../lean/CirculantEntropy/TwoBits.lean#L34) |
| Section 8, two-bit example and exact fibre computation. information | [`Circulant.Conditional.Example.information`](../lean/CirculantEntropy/TwoBits.lean#L38) |
| Section 8, two-bit example and exact fibre computation. conditioned | [`Circulant.Conditional.Example.conditioned`](../lean/CirculantEntropy/TwoBits.lean#L47) |
| Section 8. Conditional entropy 11/8 bits and shared-input collision probability 15/32 | [`Circulant.Conditional.Example.at_rows`](../lean/CirculantEntropy/TwoBits.lean#L54) |
| Corollary 7.1. The sum of 2 raised to the negative record length over all transfer messages is at most one. | [`BinaryToeplitz.Online.message_mass`](../lean/CirculantEntropy/ProbeMessage.lean#L53) |
| Corollary 7.1. If the message determines an observation of a finite uniform input, its expected length bounds the entropy of the observation. | [`BinaryToeplitz.Online.message_bound`](../lean/CirculantEntropy/ProbeMessage.lean#L71) |
| Corollary 7.1. An address is listed exactly when it occurs on both sides of the cut in the chosen intervals. | [`BinaryToeplitz.Online.sent_iff`](../lean/CirculantEntropy/ProbeModel.lean#L62) |
| Corollary 7.1. Two runs with the same outside inputs and transfer message give the same replies throughout the gap and the output block. | [`BinaryToeplitz.Online.decode`](../lean/CirculantEntropy/ProbeModel.lean#L139) |
| Corollary 7.1. Averaging over every replacement of a fixed input block preserves the uniform input average. | [`BinaryToeplitz.Online.sum_replace`](../lean/CirculantEntropy/ProbeInput.lean#L80) |
| Corollary 7.1. Changing only the first block changes the final answers by the corresponding difference of matrix products. | [`BinaryToeplitz.Online.output_difference`](../lean/CirculantEntropy/ProbeInput.lean#L95) |
| Corollary 7.1. The mean length of the transfer message is at least the entropy of the image of the uniform input block. | [`BinaryToeplitz.Online.block_entropy`](../lean/CirculantEntropy/ProbeInput.lean#L134) |
| Corollary 7.1. For one admissible block the mean number of transmitted addresses is at least hL/(7200w) when the entropy is at least hL/1200 and hL is at least 2400. | [`BinaryToeplitz.Online.transfer_lower`](../lean/CirculantEntropy/ProbeLower.lean#L37) |
| Corollary 7.1. Every weight assigned to a cell at an update is nonnegative. | [`BinaryToeplitz.Online.toll_nonneg`](../lean/CirculantEntropy/ProbeCount.lean#L33) |
| Corollary 7.1. Summing the contributions of touched addresses bounds the number of transferred cells for a fixed scale and start. | [`BinaryToeplitz.Online.amount_upper`](../lean/CirculantEntropy/ProbeCount.lean#L61) |
| Corollary 7.1. An update can belong to a fixed-length interval at no more starting positions than its length. | [`BinaryToeplitz.Online.start_count`](../lean/CirculantEntropy/ProbeWeight.lean#L23) |
| Corollary 7.1. For a fixed cell and update, the weight summed over all starts and scales is at most one plus the sum of gap-to-height ratios. | [`BinaryToeplitz.Online.one_probe`](../lean/CirculantEntropy/ProbeWeight.lean#L69) |
| Corollary 7.1. Under separation and fit the weighted sum of transfer counts is bounded by the total number of distinct cell visits per update times one plus the ratio sum. | [`BinaryToeplitz.Online.weighted_total`](../lean/CirculantEntropy/ProbeUpper.lean#L36) |
| Corollary 7.1. One fixed vector gives the average cost bound for a family satisfying the size, separation, gap sum and entropy scale conditions. | [`BinaryToeplitz.Online.scale_family`](../lean/CirculantEntropy/ProbeMean.lean#L65) |
| Corollary 7.1. The exponent stride k is positive. | [`BinaryToeplitz.Online.Schedule.stride_pos`](../lean/CirculantEntropy/ProbeSchedule.lean#L32) |
| Corollary 7.1. If b is the number of scales, then D is at most 4kb. | [`BinaryToeplitz.Online.Schedule.count_cost`](../lean/CirculantEntropy/ProbeSchedule.lean#L34) |
| Corollary 7.1. Each selected exponent e satisfies D ≤ 4e. | [`BinaryToeplitz.Online.Schedule.level`](../lean/CirculantEntropy/ProbeSchedule.lean#L39) |
| Corollary 7.1. Every exponent is at most twice the integer part of D/4 plus one. | [`BinaryToeplitz.Online.Schedule.top`](../lean/CirculantEntropy/ProbeSchedule.lean#L43) |
| Corollary 7.1. For D at least 65, 2(D+2) is at most 2 raised to the integer part of D/4. | [`BinaryToeplitz.Online.Schedule.wide`](../lean/CirculantEntropy/ProbeSchedule.lean#L54) |
| Corollary 7.1. Every block height is at least D. | [`BinaryToeplitz.Online.Schedule.height`](../lean/CirculantEntropy/ProbeSchedule.lean#L58) |
| Corollary 7.1. The length of the gap does not exceed the height. | [`BinaryToeplitz.Online.Schedule.short`](../lean/CirculantEntropy/ProbeSchedule.lean#L63) |
| Corollary 7.1. The total length of the three intervals is at most h(D+2). | [`BinaryToeplitz.Online.Schedule.length_bound`](../lean/CirculantEntropy/ProbeSchedule.lean#L69) |
| Corollary 7.1. Each triple of intervals fits in the stream for every chosen start. | [`BinaryToeplitz.Online.Schedule.fit`](../lean/CirculantEntropy/ProbeSchedule.lean#L77) |
| Corollary 7.1. Two raised to the stride k is at least 4D². | [`BinaryToeplitz.Online.Schedule.wide_gap`](../lean/CirculantEntropy/ProbeSchedule.lean#L89) |
| Corollary 7.1. A later scale has a gap longer than the entire triple at an earlier scale. | [`BinaryToeplitz.Online.Schedule.separated`](../lean/CirculantEntropy/ProbeSchedule.lean#L100) |
| Corollary 7.1. The sum of the ratios g/h is at most two. | [`BinaryToeplitz.Online.Schedule.delay_sum`](../lean/CirculantEntropy/ProbeUniform.lean#L25) |
| Corollary 7.1. For the chosen integer scales there is a common vector with an average lower bound at every word size. | [`BinaryToeplitz.Online.Schedule.mean`](../lean/CirculantEntropy/ProbeUniform.lean#L48) |
| Corollary 7.1. The real base-two logarithm of a positive integer lies between its integer logarithm and the next integer. | [`BinaryToeplitz.Online.log_bounds`](../lean/CirculantEntropy/ProbeLog.lean#L26) |
| Corollary 7.1. The base-two logarithm is increasing on positive arguments. | [`BinaryToeplitz.Online.log_mono`](../lean/CirculantEntropy/ProbeLog.lean#L41) |
| Corollary 7.1. An argument of at least two has base-two logarithm at least one. | [`BinaryToeplitz.Online.one_le_lg`](../lean/CirculantEntropy/ProbeLog.lean#L44) |
| Corollary 7.1. For N at least 2^64, L is at least 64 and the number of scales is at least L/(32 log₂ L). | [`BinaryToeplitz.Online.scale_count`](../lean/CirculantEntropy/ProbeLog.lean#L47) |
| Corollary 7.1. A fixed vector forces the explicit mean lower bound for every deterministic machine computing the specified answers. | [`BinaryToeplitz.Online.deterministic`](../lean/CirculantEntropy/ProbeLog.lean#L76) |
| Corollary 7.1. The number of distinct addresses touched by a decision tree is at most the number of probes on its execution path. | [`BinaryToeplitz.Online.Plan.card_le`](../lean/CirculantEntropy/ProbePlan.lean#L45) |
| Corollary 7.1. An untouched address retains its value. | [`BinaryToeplitz.Online.Plan.no_write`](../lean/CirculantEntropy/ProbePlan.lean#L55) |
| Corollary 7.1. Agreement on touched addresses suffices for the same local behavior of an adaptive decision tree. | [`BinaryToeplitz.Online.Plan.locality`](../lean/CirculantEntropy/ProbePlan.lean#L66) |
| Corollary 7.1. The sum of distinct address counts over updates is at most the number of probes, counting repetitions. | [`BinaryToeplitz.Online.total_le_probes`](../lean/CirculantEntropy/ProbePlan.lean#L101) |
| Corollary 7.1. The expectation bound holds on some deterministic input for zero-error random tapes on any probability space with measurable costs up to null sets. | [`BinaryToeplitz.Online.online_convolution`](../lean/CirculantEntropy/ProbeRandom.lean#L49) |
| Corollary 7.1. The independent decision tree interpreter and the proof model have the same answer, memory and probe count. | [`CirculantClaim.CellProbe.run_eq`](../lean/Solution.lean#L268) |
| Corollary 7.1. The independent interface and the proof model agree on the memory before every update. | [`CirculantClaim.CellProbe.memory_eq`](../lean/Solution.lean#L280) |
| Corollary 7.1. The total probe count in the independent statement equals that of its translated algorithm. | [`CirculantClaim.CellProbe.probes_eq`](../lean/Solution.lean#L288) |
| Corollary 7.1. Correctness for an individual input in the independent statement implies correctness in the transfer model. | [`CirculantClaim.CellProbe.correct_to`](../lean/Solution.lean#L296) |
| Section 1. Each integer correlation lies between zero and n for every input. | [`Circulant.RowCount.coordinate`](../lean/CirculantEntropy/ProbeRows.lean#L21) |
| Section 1. The whole output takes at most (n+1)^s values, even if rows repeat. | [`Circulant.RowCount.range_size`](../lean/CirculantEntropy/ProbeRows.lean#L36) |
| Section 1. A finite observation has entropy at most the base-two logarithm of any positive bound on its range size. | [`Circulant.RowCount.entropy_range`](../lean/CirculantEntropy/ProbeRows.lean#L52) |
| Section 1. Entropy of s successive rows is at most s log₂(n+1), so retaining n/10 bits requires at least n/(10 log₂(n+1)) rows. | [`Circulant.RowCount.necessary`](../lean/CirculantEntropy/ProbeRows.lean#L74) |
| Section 2. An observation of d binary columns has at least 2^(n−d) inputs in its zero fibre. | [`Circulant.BlockCount.at_least`](../lean/CirculantEntropy/BlockCount.lean#L26) |
| Section 2. For every nonzero binary row and every admissible window of d columns, the annihilation event has exactly 2^(n−d) inputs. | [`Circulant.BlockCount.exact_count`](../lean/CirculantEntropy/BlockCount.lean#L70) |
| Section 2. Counting nonzero rows gives the union bound for 22 blocks and the strict probability bounds 22/2^15 and 1/1000. | [`Circulant.BlockCount.bad_bound`](../lean/CirculantEntropy/BlockCount.lean#L82) |
