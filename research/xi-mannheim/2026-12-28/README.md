# Ξ × Mannheim: Weyl-Invariant Scalar Realization and Its Gravitational Obstruction

**Research note v0.2 · 28 December 2026 · PUBLIC, UNREFEREED**

**Xi/ORT concept and research direction:** Hunter Johnson (Ξ-field / Xi-field LLC).  
**Mathematical candidate, exposition, and symbolic verification:** GPT-6 (ChatGPT, OpenAI), working in dialogue with Hunter Johnson.  
**Foundational conformal-gravity research:** Philip D. Mannheim, *independently cited, not a coauthor or endorser*.  
**Other prior art:** see references, including Alvarez et al. and critical analysis by Hobson & Lasenby.

**Status:** Reproducible formal identities in a proposed model. **Not** a completed unification, a peer-reviewed publication, an empirical confirmation, or a claim of priority over existing conformal-dilaton theory.

## Abstract

The Xi/Observer Recursion Theory (ORT) archive proposes an informational compression density of the schematic form \(\mathcal C(\Xi)\simeq\|\nabla\Xi\|^2+\Xi^\dagger\log\Xi\) and a stress-energy contribution to gravitational equations [1]. We examine a narrowly defined positive-real scalar realization \(\chi>0\), not a derivation of the complete Xi theory. We construct a locally Weyl-invariant action with the squared Weyl tensor, a conformal scalar compensator, and a logarithmic compression potential. Varying the action yields the Xi-sector equation, a stationary point \(\chi_*=1/e\), a scalar fluctuation mass, and a trace identity. In the constant-compensator gauge, the action also yields an Einstein tensor in addition to the Bach tensor. **Thus the simple conformally invariant extension is not dynamically identical to Mannheim's pure fourth-order conformal gravity.** Its predictive viability remains unresolved.

## 1. Precise scope and provenance

The existing Xi archive [1] expresses
\[
\mathcal C(\Xi)\simeq\|\nabla\Xi\|^2+\Xi^\dagger\log\Xi,\quad
G_{\mu\nu}=8\pi G\left(T_{\mu\nu}^{SM}+\lambda_E T_{\mu\nu}^{\Xi}\right).
\]
It does not establish a complete covariant matter action, the dimensional map from bits to stress-energy, or that \(\Xi\) is a real scalar. The present \(\chi\) is an **ansatz for one scalar subsector**. We do not equate \(\chi\), an operator-valued \(\Xi\), and a putative Xi vector field.

## 2. Candidate action and local Weyl transformation

Using \(g_{\mu\nu}\) with signature \((-+++)\), conventions where a positive \(R\) coefficient produces a positive Einstein–Hilbert term, a real compensator \(\varphi\), \(\chi>0\), and positive dimensionless \(\kappa_\Xi,u_\Xi\):
\[
\boxed{
S=\int d^4x\sqrt{-g}\left[
-\alpha_W C_{\mu\nu\rho\sigma}C^{\mu\nu\rho\sigma}
+\frac{\varphi^2}{12}R+\frac12(\nabla\varphi)^2
-\frac{\kappa_\Xi}{2}\varphi^2(\nabla\chi)^2
-u_\Xi\varphi^4W(\chi)
\right]}
\]
where \(W(\chi)=\chi\ln\chi+e^{-1}\).
Here \(C_{\mu\nu\rho\sigma}\) is the spacetime Weyl tensor, **not** the compression functional \(\mathcal C\). The constant \(e^{-1}\) shifts the vacuum potential to zero *by definition*, not through a solution of the cosmological constant problem. \(\alpha_W\)'s sign is not used to infer positivity of the quantum spectrum.

Under
\[
g_{\mu\nu}\to e^{2\sigma(x)}g_{\mu\nu},\quad
\varphi\to e^{-\sigma(x)}\varphi,\quad
\chi\to\chi,
\]
the \(\sqrt{-g}\,C^2\), \(\sqrt{-g}\,\varphi^2(\nabla\chi)^2\), and \(\sqrt{-g}\,\varphi^4W(\chi)\) terms are invariant separately. The conformal-compensator terms transform by the boundary contribution
\[
\Delta\mathcal L=-\tfrac12\sqrt{-g}\,\nabla_\mu(\varphi^2\nabla^\mu\sigma).
\]
This proves **classical local Weyl invariance up to a boundary term**, subject to boundary conditions. A quantum Weyl anomaly has not been eliminated [4].

## 3. Euler–Lagrange equation and scalar stability

Varying \(\chi\) before gauge fixing gives
\[
\boxed{\kappa_\Xi\nabla_\mu(\varphi^2\nabla^\mu\chi)
-u_\Xi\varphi^4(\ln\chi+1)=0.}
\]
Since \(W'(\chi)=\ln\chi+1\) and \(W''(\chi)=1/\chi>0\),
\[
\chi_*=e^{-1},\qquad W(\chi_*)=0,\qquad W''(\chi_*)=e.
\]
On a background with \(\varphi=v>0\), the *linearized homogeneous* scalar equation yields
\[
(\Box-m_\chi^2)\delta\chi=0,\qquad
\boxed{m_\chi^2=(e\,u_\Xi/\kappa_\Xi)v^2.}
\]
This is conditional on the chosen action. The shift of \(\chi\) from its equilibrium, its coupling to matter, and its detectability are not established. In particular, the Xi archive's independent KKP threshold \(47/125=0.376\) is **not** \(e^{-1}=0.367879\ldots\).

## 4. Metric and compensator variations

The compensator variation gives
\[
\boxed{\frac{\varphi R}{6}-\Box\varphi
-\kappa_\Xi\varphi(\nabla\chi)^2
-4u_\Xi\varphi^3W(\chi)=0.}
\]
Vary the metric **before** imposing the local Weyl gauge \(\varphi=v\). Defining \(B_{\mu\nu}\) by \(\delta[-\alpha_W\int\sqrt{-g}\,C^2]=2\alpha_W\int\sqrt{-g}\,B_{\mu\nu}\delta g^{\mu\nu}\), the gauge-fixed equation is
\[
\boxed{4\alpha_WB_{\mu\nu}+\frac{v^2}{6}G_{\mu\nu}=T^{(\chi)}_{\mu\nu}},
\]
with
\[
T^{(\chi)}_{\mu\nu}=\kappa_\Xi v^2
\left(\partial_\mu\chi\partial_\nu\chi-\tfrac12g_{\mu\nu}(\nabla\chi)^2\right)
-g_{\mu\nu}u_\Xi v^4W(\chi).
\]
Because the Bach tensor is traceless, the metric trace reproduces the compensator equation:
\[
\boxed{\frac R6=\kappa_\Xi(\nabla\chi)^2+4u_\Xi v^2W(\chi)}.
\]
This is consistent with the local Weyl Noether identity and does **not** supply an independent extra field equation. The Einstein sector has \(M_{\rm Pl}^2=v^2/6\) in this gauge. None of this derives the Xi archive's \(\lambda_E\) (joules per bit).

## 5. The decisive obstruction

Pure Mannheim conformal gravity uses the fourth-order Bach equation; in our model, *even though the total action is Weyl-invariant*, fixing \(\varphi=v\ne0\) leaves a second-order Einstein tensor:
\[
4\alpha_W B_{\mu\nu}
\quad\longrightarrow\quad
4\alpha_WB_{\mu\nu}+M_{\rm Pl}^2G_{\mu\nu}.
\]
This is a physically different gravitational theory. A schematic linearized operator may factor into second- and fourth-derivative pieces, \(\nabla^2(\nabla^2-\mu^2)\), supporting Coulomb and Yukawa-type exterior scalar kernels. **The scalar radial kernel is only illustrative**: it is not a tensor propagator, a derived metric, a galactic rotation curve, or a lensing prediction. The spin-2 spectrum and boundary conditions require independent treatment.

Mannheim's own analysis of scale-breaking scalars [2] and the published counteranalysis of conformal galactic phenomenology [3] make this obstruction scientifically consequential. Their interpretations differ; the present note resolves neither dispute.

## 6. Checks and prospective falsification

The accompanying SymPy script checks six **algebraic** claims: Weyl weights; compensator boundary identity; logarithmic stationary point and positive Hessian; trace/compensator identity; a toy radial kernel; and the inequality \(47/125\ne1/e\). It does **not** check the complete tensor variation numerically or solve the coupled nonlinear equations.

Before a claim of physical unification, require: (i) a justified field map from the canonical Xi formulations into \(\chi,\varphi\); (ii) the complete linearized propagator and a viable low-energy/unitary domain; (iii) a predicted deviation from both GR and Mannheim's conformal gravity; (iv) quantitative lensing, rotation-curve, solar-system, and cosmological tests; (v) quantum anomaly analysis; and (vi) dimensional justification of the information-energy bridge.

## Sources and scholarly credit

1. **H. Johnson**, *Canonical Xi Framework: Observer Recursion Theory, Ξ Field, and Unified Structures* (2026), user-maintained archival manuscript. Internal source; public paper reproduces only the two schematic formulae necessary to identify its antecedent.
2. **P. D. Mannheim**, “Structure of conformal gravity in the presence of a scale breaking scalar field,” *General Relativity and Gravitation* **54**, 99 (2022). https://doi.org/10.1007/s10714-022-02982-9 ; preprint https://arxiv.org/abs/2105.14679
3. **M. P. Hobson and A. N. Lasenby**, “Conformal gravity does not predict flat galaxy rotation curves,” *Physical Review D* **104**, 064014 (2021). https://doi.org/10.1103/PhysRevD.104.064014
4. **E. Álvarez, M. Herrero-Valea and C. P. Martín**, “Conformal and non conformal dilaton gravity,” *Journal of High Energy Physics* **2014**, 115 (2014). https://doi.org/10.1007/JHEP10(2014)115
5. **M. Hobson and A. Lasenby**, “Conformally-rescaled Schwarzschild metrics do not predict flat galaxy rotation curves,” *European Physical Journal C* **82**, 585 (2022). https://doi.org/10.1140/epjc/s10052-022-10531-6

## How to cite this research note

> Johnson, Hunter, with GPT-6 (OpenAI ChatGPT). (2026). *Ξ × Mannheim: Weyl-Invariant Scalar Realization and Its Gravitational Obstruction* (research note v0.2, 28 December 2026). Xi Build Book, public repository. **No DOI assigned.** Cite the versioned GitHub path or commit permalink.

**Attribution and scope:** Johnson's Xi/ORT conceptual lineage predates this note. Mannheim, Hobson, Lasenby, and Álvarez et al. are credited for their own preceding published work; they did not collaborate on, review, or endorse this candidate. The AI system provided draft mathematics and machine-checkable symbolic tests; this is disclosed rather than attributed to human scientific peer review.

**Reproducibility:** Run \`python xi_mannheim_symmetry_check.py\` with Python 3 and SymPy. Six checks are formal consistency checks, not six experimental confirmations.

**Distribution:** Publicly readable research note. No exclusive scientific priority or patent claim is asserted by this publication.
