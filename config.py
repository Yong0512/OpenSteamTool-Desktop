"""
OpenSteamToolDesktop 全局配置常量模块
======================================

合并自 config.py 和 constants.py，统一管理应用配置、URL、颜色、HTTP 等所有常量。
"""
from __future__ import annotations

import os
from pathlib import Path


# ============ 应用信息 ============
APP_NAME: str = "OpenSteamToolDesktop"
APP_VERSION: str = "1.0.3"

# ============ 配置路径 ============
CONFIG_DIR: str = str(Path.home() / f".{APP_NAME}")
os.makedirs(CONFIG_DIR, exist_ok=True)
CONFIG_FILE: str = os.path.join(CONFIG_DIR, "config.json")

# ============ GitHub 仓库 ============
GITHUB_REPO_OWNER: str = "yong0512"
GITHUB_REPO_NAME: str = "OpenSteamToolDesktop"
GITHUB_REPO_URL: str = f"https://github.com/{GITHUB_REPO_OWNER}/{GITHUB_REPO_NAME}"
GITHUB_RELEASES_URL: str = f"{GITHUB_REPO_URL}/releases"
GITHUB_ISSUES_URL: str = f"{GITHUB_REPO_URL}/issues/new"
GITHUB_API_LATEST_RELEASE: str = f"https://api.github.com/repos/{GITHUB_REPO_OWNER}/{GITHUB_REPO_NAME}/releases/latest"
GITHUB_API_LATEST: str = GITHUB_API_LATEST_RELEASE  # 别名

# ============ OpenSteamTool 仓库预设（DLL 发布位置）============
# 预设更新源：key 为标识，value 为 (owner, repo, 显示名称)
OPENSTEAMTOOL_REPO_PRESETS: dict[str, tuple[str, str, str]] = {
    "custom": ("", "", "自定义"),
    "OpenSteam001/OpenSteamTool": ("OpenSteam001", "OpenSteamTool", "OpenSteam001/OpenSteamTool"),
    "pvzcxw/OpenSteamTool-plus": ("pvzcxw", "OpenSteamTool-plus", "pvzcxw/OpenSteamTool-plus"),
}

# 默认更新源
DEFAULT_OPENSTEAMTOOL_SOURCE: str = "OpenSteam001/OpenSteamTool"


def get_opensteamtool_repo_url(source: str | None = None) -> str:
    """根据更新源标识获取仓库 URL"""
    preset = OPENSTEAMTOOL_REPO_PRESETS.get(source or DEFAULT_OPENSTEAMTOOL_SOURCE)
    if preset and preset[0] and preset[1]:
        return f"https://github.com/{preset[0]}/{preset[1]}"
    # 回退默认值
    default = OPENSTEAMTOOL_REPO_PRESETS[DEFAULT_OPENSTEAMTOOL_SOURCE]
    return f"https://github.com/{default[0]}/{default[1]}"


def get_opensteamtool_releases_url(source: str | None = None) -> str:
    """根据更新源标识获取 releases URL"""
    return f"{get_opensteamtool_repo_url(source)}/releases"


def get_opensteamtool_owner_repo(source: str | None = None) -> tuple[str, str]:
    """根据更新源标识获取 (owner, repo)"""
    preset = OPENSTEAMTOOL_REPO_PRESETS.get(source or DEFAULT_OPENSTEAMTOOL_SOURCE)
    if preset and preset[0] and preset[1]:
        return preset[0], preset[1]
    default = OPENSTEAMTOOL_REPO_PRESETS[DEFAULT_OPENSTEAMTOOL_SOURCE]
    return default[0], default[1]


# 保留原常量作为默认值（向后兼容）
OPENSTEAMTOOL_REPO_URL: str = get_opensteamtool_repo_url()
OPENSTEAMTOOL_RELEASES_URL: str = get_opensteamtool_releases_url()

# ============ Steam 下载 ============
STEAM_DOWNLOAD_URL: str = "https://store.steampowered.com/about/"

# ============ CDN & API URLs ============
STEAM_STORE_API: str = "https://store.steampowered.com/api/appdetails"
STEAM_STORE_SEARCH_API: str = "https://store.steampowered.com/api/storesearch"
STEAM_STORE_SEARCH_RESULTS: str = "https://store.steampowered.com/search/results/"
STEAM_CDN_BASE: str = "https://cdn.akamai.steamstatic.com/steam/apps"
STEAM_CDN_API: str = (
    "https://api.steampowered.com/IContentServerDirectoryService/"
    "GetServersForSteamPipe/v1/?cell_id=33&max_servers=30"
)
STEAMCMD_API: str = "https://api.steamcmd.net/v1/info"
SUDAMA_API_DEPOT_KEYS: str = "https://api.sudama.app/v1/depotkeys"
TOKEN_API: str = "https://api.993499094.xyz/appaccesstokens.json"
DEPOT_KEYS_API_ALT: str = "https://api.993499094.xyz/depotkeys.json"

# ============ 主题 ============
DEFAULT_THEME_MODE: str = "dark"
DEFAULT_THEME_COLOR: str = "#0078d4"
COLOR_PRIMARY: str = DEFAULT_THEME_COLOR  # 别名

# ============ 语言 ============
DEFAULT_LANGUAGE: str = "zh_CN"

# ============ 日志 ============
LOG_LEVEL: str = "INFO"
CRASH_LOG_ENABLED: bool = False

# ============ HTTP 配置 ============
HTTP_DEFAULT_TIMEOUT: float = 15.0
HTTP_COVER_TIMEOUT: float = 5.0
HTTP_MAX_RETRIES: int = 2
SSL_VERIFY: bool = False  # Windows 兼容性：禁用 SSL 证书验证

STEAM_USER_AGENT: str = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/91.0.4472.124 Safari/537.36"
)

# ============ Lua 配置 ============
LUA_DIR_RELATIVE: str = "config/lua"

# ============ 颜色常量 ============
COLOR_SUCCESS: str = "#52c41a"
COLOR_ERROR: str = "#f5222d"
COLOR_WARNING: str = "#ff9800"

# ============ 文字颜色 ============
TEXT_COLOR: str = "#FFFFFF"  # 所有文字统一白色

# ============ Steam CDN 备用列表 ============
FALLBACK_CDN_HOSTS: list[str] = [
    "cache1-steamcontent.com",
    "cache2-steamcontent.com",
    "cache3-steamcontent.com",
    "cache4-steamcontent.com",
    "cache5-steamcontent.com",
    "cache6-steamcontent.com",
    "cache7-steamcontent.com",
    "cache8-steamcontent.com",
    "cache9-steamcontent.com",
    "cache10-steamcontent.com",
]
