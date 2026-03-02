"""Light wrapper around pretrained torchvision models for single-image classification."""

from PIL import Image
import ast
import torch
import torchvision.transforms as T
import torchvision.models as models


# preload the three supported architectures
_ARCHS = {
    "resnet": models.resnet18(pretrained=True),
    "alexnet": models.alexnet(pretrained=True),
    "vgg": models.vgg16(pretrained=True),
}

# mapping from imagenet class index to human label
with open("imagenet1000_clsid_to_human.txt") as f:
    _IMAGENET_LABELS = ast.literal_eval(f.read())


def classify_image(path: str, arch: str) -> str:
    """Run a forward pass on an image and return the top ImageNet label.

    Parameters
    ----------
    path : str
        Filesystem path to the image to classify.
    arch : str
        One of ``"resnet"``, ``"alexnet"`` or ``"vgg"``.

    Returns
    -------
    str
        A human-readable label corresponding to the model's top prediction.
    """
    if arch not in _ARCHS:
        raise ValueError(f"unsupported architecture '{arch}'")

    img = Image.open(path).convert("RGB")
    preprocess = T.Compose([
        T.Resize(256),
        T.CenterCrop(224),
        T.ToTensor(),
        T.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
    tensor = preprocess(img).unsqueeze(0).to(torch.float32)

    model = _ARCHS[arch].eval()
    with torch.no_grad():
        output = model(tensor)
    idx = output.argmax(dim=1).item()
    return _IMAGENET_LABELS[idx]
