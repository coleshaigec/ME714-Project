"""Configuration objects for the ME714 analytic model."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ArrivalConfig:
    """Arrival-process parameters.

    Attributes:
        lambda_base:
            Baseline terminal-to-deicing arrival rate, measured in aircraft/min.
            Must be positive.
        lambda_peak:
            Peak terminal-to-deicing arrival rate during the Gaussian demand pulse,
            measured in aircraft/min. Must be positive.
        t0:
            Time at which the Gaussian arrival pulse reaches its maximum, measured
            in minutes from the start of the analysis horizon.
        sigma_lambda:
            Width/taper parameter for the Gaussian arrival pulse. Must be positive.
        c_a:
            Arrival-process coefficient of variation used in the G/G/k queueing
            approximation. Must be nonnegative.
    """

    lambda_base: float
    lambda_peak: float
    t0: float
    sigma_lambda: float
    c_a: float


@dataclass(frozen=True)
class DeicingConfig:
    """De-icing service-process parameters.

    Attributes:
        mu_di:
            De-icing server service rate, measured in aircraft/min per server.
            Must be positive.
        eta:
            Congestion-propagation sensitivity parameter used to map de-icing
            variability/utilization into taxi/takeoff congestion pressure.
            Must be nonnegative.
        c_s:
            De-icing service-time coefficient of variation used in the G/G/k
            queueing approximation. Must be nonnegative.

    Modeling notes:
        De-icing servers are assumed to be statistically identical.
    """

    mu_di: float
    eta: float
    c_s: float


@dataclass(frozen=True)
class DepartureConfig:
    """Taxi/takeoff process parameters.

    Attributes:
        beta:
            Taxi/takeoff congestion sensitivity parameter. Must be nonnegative.
        p:
            Taxi/takeoff congestion nonlinearity/explosion parameter. Must be
            nonnegative.
        t_0:
            Mean taxi/takeoff sojourn time under zero congestion, measured in
            minutes. Must be nonnegative.
        c_t:
            Taxi/takeoff sojourn-time coefficient of variation. Must be
            nonnegative.
    """

    beta: float
    p: float
    t_0: float
    c_t: float


@dataclass(frozen=True)
class AnalyticModelConfig:
    """Complete analytic-model configuration.

    Attributes:
        arrival:
            Parameters governing the external arrival process.
        deicing:
            Parameters governing the de-icing service process.
        departure:
            Parameters governing the taxi/takeoff process.

    Notes:
        This object is the Python equivalent of a MATLAB parameter struct:
        a single immutable package of model parameters passed into analytic
        model functions.
    """

    arrival: ArrivalConfig
    deicing: DeicingConfig
    departure: DepartureConfig


def define_system_parameters() -> AnalyticModelConfig:
    """Build the baseline analytic-model configuration.

    Numerical values in this baseline configuration are placeholders until
    calibrated, justified, or swept in the report.

    Returns:
        Complete analytic-model configuration.
    """

    arrival_config = ArrivalConfig(
        lambda_base=2.0,
        lambda_peak=5.0,
        t0=100.0,
        sigma_lambda=2.0,
        c_a=5.0,
    )

    deicing_config = DeicingConfig(
        mu_di=2.0,
        eta=0.2,
        c_s=5.0,
    )

    departure_config = DepartureConfig(
        beta=0.5,
        p=1.0,
        t_0=5.0,
        c_t=2.0,
    )

    return AnalyticModelConfig(
        arrival=arrival_config,
        deicing=deicing_config,
        departure=departure_config,
    )
