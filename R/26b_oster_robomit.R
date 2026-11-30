# =============================================================================
# 26b_oster_robomit.R
# Comprobación del delta de Oster de R/26_sensibilidad.R con el paquete robomit
# (o_delta, o_beta). Mismas muestras y controles. Resultado en
# results/tables/26_oster_robomit.txt. Tarda unos 15 minutos (versión A ajusta
# unas 1 800 variables indicadoras de distrito). Sin ponderar coincide exactamente;
# en la versión A ponderada robomit usa varianzas sin pesos, por eso difiere.
# =============================================================================

source("R/00_setup.R")
suppressMessages({library(fixest); library(robomit)})
b <- leer_base()
m22 <- b[en_muestra & anio >= 2022 & !is.na(gen_ia)]
m22 <- m22[complete.cases(m22[, c("ly", "gen_ia", "gen_repr", CTRL_22), with = FALSE])]
rhs <- paste(c("gen_ia", "gen_repr", CTRL_22), collapse = " + ")
f_largo <- as.formula(paste("ly ~", rhs, "| ubigeo + anio"))
for (pond in c(FALSE, TRUE)) {
  m <- if (pond) feols(f_largo, m22, weights = ~factor) else feols(f_largo, m22)
  d <- as.data.frame(m22[obs(m)])
  d$wv <- if (pond) d$factor / mean(d$factor) else 1
  wA <- if (pond) "wv" else NULL
  conA <- paste(c("gen_repr", CTRL_22, "factor(ubigeo)", "factor(anio)"), collapse = " + ")
  r1 <- summary(lm(as.formula(paste("ly ~ gen_ia +", conA)), d, weights = wv))$r.squared
  a0 <- o_delta(y = "ly", x = "gen_ia", con = conA, w = wA, beta = 0, R2max = 1.3 * r1, type = "lm", data = d)
  a1 <- o_beta(y = "ly", x = "gen_ia", con = conA, w = wA, delta = 1, R2max = 1.3 * r1, type = "lm", data = d)
  dm <- as.data.frame(demean(as.matrix(d[, c("ly", "gen_ia", "gen_repr", CTRL_22)]), f = d[, c("ubigeo", "anio")], weights = d$wv))
  dm$wv <- d$wv
  conB <- paste(c("gen_repr", CTRL_22), collapse = " + ")
  r1b <- summary(lm(as.formula(paste("ly ~ gen_ia +", conB)), dm, weights = wv))$r.squared
  b0 <- o_delta(y = "ly", x = "gen_ia", con = conB, w = wA, beta = 0, R2max = 1.3 * r1b, type = "lm", data = dm)
  b1 <- o_beta(y = "ly", x = "gen_ia", con = conB, w = wA, delta = 1, R2max = 1.3 * r1b, type = "lm", data = dm)
  cat("\n=== ponderado:", pond, "===\nA:\n"); print(as.data.frame(a0)); print(as.data.frame(a1)[1,])
  cat("B:\n"); print(as.data.frame(b0)[1,]); print(as.data.frame(b1)[1,])
}
