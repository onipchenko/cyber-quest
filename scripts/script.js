const STORAGE_KEY_PLAYER = 'cyber_quest_player';
const STORAGE_KEY_CONTRACTS = 'cyber_quest_contracts';

let playerData = {
    name: "C-Y-D-A-K",
    class: "NETRUNNER",
    level: 1,
    currentXP: 0,
    maxXPForLevel: 1000
};

function loadPlayerData() {
    try {
        const raw = localStorage.getItem(STORAGE_KEY_PLAYER);
        if (raw) {
            const parsed = JSON.parse(raw);
            playerData = Object.assign(playerData, parsed);
        }
    } catch (e) {
        console.warn('Failed to load player data from localStorage', e);
    }
}

function savePlayerData() {
    try {
        localStorage.setItem(STORAGE_KEY_PLAYER, JSON.stringify(playerData));
    } catch (e) {
        console.warn('Failed to save player data to localStorage', e);
    }
}

function updatePlayerStats() {
    document.getElementById("name").textContent = playerData.name;
    document.getElementById("lvl").textContent = playerData.level;
    const percent = (playerData.currentXP / playerData.maxXPForLevel) * 100;
    document.getElementById("procents").textContent = Math.floor(percent) + "%";
    const fill = document.getElementById("xp-fill");
    if (fill) {
        fill.style.width = Math.min(Math.max(percent, 0), 100) + "%";
    }
}

function addXP(amount) {
    if (!amount || amount <= 0) return;
    playerData.currentXP += amount;
    while (playerData.currentXP >= playerData.maxXPForLevel) {
        playerData.currentXP -= playerData.maxXPForLevel;
        playerData.level += 1;
        playerData.maxXPForLevel = Math.round(playerData.maxXPForLevel * 1.2);
    }
    updatePlayerStats();
    savePlayerData();
}

loadPlayerData();
updatePlayerStats();

let contracts = [
    { id: 1, title: "Взлом сервера Hexlet", reward: 500, status: "IN PROGRESS" },
    { id: 2, title: "Перевоз Колледжа", reward: 500, status: "PENDING" },
    { id: 3, title: "Патч DISCORD-бота", reward: 500, status: "PENDING" }
];

function loadContracts() {
    try {
        const raw = localStorage.getItem(STORAGE_KEY_CONTRACTS);
        if (raw) {
            const parsed = JSON.parse(raw);
            if (Array.isArray(parsed) && parsed.length) contracts = parsed;
        }
    } catch (e) {
        console.warn('Failed to load contracts from localStorage', e);
    }
}

function saveContracts() {
    try {
        localStorage.setItem(STORAGE_KEY_CONTRACTS, JSON.stringify(contracts));
    } catch (e) {
        console.warn('Failed to save contracts to localStorage', e);
    }
}

function renderContracts() {
    const container = document.getElementById("contracts-container");

    const allCardsHtml = contracts.map(contract => `
        <div class="contract-card" onclick="completeContract(${contract.id})">
            <h3>${contract.title}</h3>
            <p>Награда: ${contract.reward} XP</p>
            <p>Статус: ${contract.status}</p>
        </div>
    `).join("");

    container.innerHTML = allCardsHtml;
}

function completeContract(id) {
    const index = contracts.findIndex(c => c.id === id);
    if (index !== -1) {
        addXP(contracts[index].reward);
        contracts.splice(index, 1);
        saveContracts();
        renderContracts();
    }
}

renderContracts();

function generateRandomContract() {
    const jobs = [ "Взлом сервера MegaCorp", "Взлом торговой сети", "Взлом банковской системы", "Взлом правительственного сервера"];
    const randomJob = jobs[Math.floor(Math.random() * jobs.length)];

    const fixedReward = 500;

    const newContract = {
        id: Date.now(),
        title: randomJob,
        reward: fixedReward,
        status: "PENDING"
    };

    contracts.push(newContract);
    saveContracts();
    renderContracts();
}

const addBtn = document.getElementById("add-contract-btn");
if (addBtn) addBtn.addEventListener("click", generateRandomContract);

loadContracts();
renderContracts();