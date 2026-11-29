def params(config):
    """
      Set parms for epochs and seed for training using the config file.
    """

    config.seed = config.get("seed", 42)
    config.epochs = config.get("epochs", 50)