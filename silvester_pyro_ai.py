import torch
import torch.nn as nn
import torch.optim as optim

# Gerät wählen (NVIDIA GPU falls aktiv, sonst CPU)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Silvester-KI läuft auf: {device}")

# 1. Trainingsdaten erzeugen (600 Muster: [Steighöhe_m, Funken_Anzahl, Leuchtdauer_s])
# Klasse 0 = F1-Lichtrakete | Klasse 1 = Crackling-Sternenwerfer | Klasse 2 = Gold-Fontäne
torch.manual_seed(2027)
X = torch.cat([
    torch.tensor([[8.0, 40.0, 2.5]]) + torch.randn(200, 3) * torch.tensor([1.5, 8.0, 0.4]),
    torch.tensor([[0.5, 120.0, 1.2]]) + torch.randn(200, 3) * torch.tensor([0.2, 15.0, 0.3]),
    torch.tensor([[3.5, 90.0, 15.0]]) + torch.randn(200, 3) * torch.tensor([0.6, 12.0, 2.0])
]).to(device)

y = torch.cat([
    torch.zeros(200, dtype=torch.long),
    torch.ones(200, dtype=torch.long),
    torch.full((200,), 2, dtype=torch.long)
]).to(device)

# 2. Neuronales Netz definieren
class PyroClassifierNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(3, 32),
            nn.ReLU(),
            nn.Linear(32, 32),
            nn.ReLU(),
            nn.Linear(32, 3)
        )
    def forward(self, x):
        return self.net(x)

model = PyroClassifierNet().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# 3. Training (150 Epochen)
for epoch in range(150):
    optimizer.zero_grad()
    loss = criterion(model(X), y)
    loss.backward()
    optimizer.step()

# 4. Genauigkeit & Live-Test
with torch.no_grad():
    preds = torch.argmax(model(X), dim=1)
    acc = (preds == y).float().mean() * 100
    print(f"Trainings-Genauigkeit: {acc:.2f} %")

    klassen = ["F1-Lichtrakete", "Crackling-Sternenwerfer", "Gold-Fontäne"]
    test_effekt = torch.tensor([[7.5, 45.0, 2.4]]).to(device)
    vorhersage = torch.argmax(model(test_effekt), dim=1).item()
    print(f"Live-Vorhersage für [7.5m, 45 Funken, 2.4s]: {klassen[vorhersage]}")
