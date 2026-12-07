__all__ = ["HamamatsuMinispectro"]

import asyncio

from yaqd_core import (
    HasMapping,
    HasMeasureTrigger,
    IsDaemon,
    IsSensor,
    UsesSerial,
)

from ._minispectro_wrapper import Minispectro


class HamamatsuMinispectro(UsesSerial, HasMapping, HasMeasureTrigger, IsSensor, IsDaemon):
    _kind = "hamamatsu-minispectro"

    def __init__(self, name, config, config_filepath):
        super().__init__(name, config, config_filepath)
        # Perform any unique initialization
        self.spectro = Minispectro()

        self._channel_names = ["counts"]
        self._channel_units = {"counts": None}
        self._channel_mappings = {"counts": ["wavelengths"]}
        self._mapping_units = {"wavelengths": "nm"}
        self._channel_shapes = {"counts": [len(self.spectro.wl)]}

    async def _measure(self):
        await asyncio.sleep(0.1)
        # # mapping
        # if "wavelengths" not in self._mappings or not np.isclose(
        #     self._mappings["wavelengths"][275], self._state["central_wavelength"]
        # ):
        #     self._mappings["wavelengths"] = self._gen_mapping()
        # # channels
        # G = 3
        # xi = self._mappings["wavelengths"]
        # x0 = self._state["central_wavelength"]
        # out = {}
        # out["counts"] = G**2 / ((xi - x0) ** 2 + G**2)
        # out["counts"] *= 100
        # out["counts"] = np.round(out["counts"], decimals=0)
        # out["counts"] += random.poisson(lam=10, size=551)


        out = {}
        out["counts"] = self.spectro.read_spectrum()[1]
        return out

    def direct_serial_write(self, message: bytes):
        raise NotImplementedError




    # async def update_state(self):
    #     """Continually monitor and update the current daemon state."""
    #     # If there is no state to monitor continuously, delete this function
    #     while True:
    #         # Perform any updates to internal state
    #         self._busy = False
    #         # There must be at least one `await` in this loop
    #         # This one waits for something to trigger the "busy" state
    #         # (Setting `self._busy = True)
    #         # Otherwise, you can simply `await asyncio.sleep(0.01)`
    #         await self._busy_sig.wait()
