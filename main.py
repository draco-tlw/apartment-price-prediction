from get_train_data import get_train_data
from gradient_descent_gpu import gradient_descent
from load_model_parameter import load_model_parameters
from plot_costs import plot_costs
from plot_model_on_train_data import plot_model_train_data
from write_model_parameters import write_model_parameters
from write_zscore_parameters import write_zscore_parameters
from zscore_normalize_features import zscore_normalize_features

x_train, y_train = get_train_data()

x_train_norm, mu, sigma = zscore_normalize_features(x_train)
write_zscore_parameters(mu, sigma)

alpha = 0.04715
iters = 100000

w, b = load_model_parameters("polynomial_regression")

w, b, j_history = gradient_descent(x_train_norm, y_train, w, b, alpha, iters)

write_model_parameters(w, b, "polynomial_regression")
plot_costs(j_history, iters)
plot_model_train_data(
    x_train_norm, y_train, w, b, "Polynomial Regression", "polynomial_regression"
)
