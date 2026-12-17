# ketos'u BatchNorm katmanlari dondurulmus olarak calistirir.
# Kucuk yiginla (batch) ince ayarda BN istatistikleri bozulup modeli cokertiyor;
# burada BN katmanlari egitimde de kayitli istatistikleri kullanir ve onlari guncellemez.
import sys, re
from torch.nn.modules.batchnorm import _BatchNorm
_orig_train = _BatchNorm.train
_orig_fwd = _BatchNorm.forward
def _train(self, mode=True):
    return _orig_train(self, False)
def _fwd(self, x):
    self.training = False
    return _orig_fwd(self, x)
_BatchNorm.train = _train
_BatchNorm.forward = _fwd
from kraken.ketos import cli
sys.argv[0] = re.sub(r'(-script\.pyw|\.exe)?$', '', sys.argv[0])
sys.exit(cli())
