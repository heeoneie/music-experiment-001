"""
webm 파일을 mp3로 변환하는 스크립트
ffmpeg 경로를 찾아서 변환 실행
"""

import os
import subprocess
import glob

def find_ffmpeg():
    """ffmpeg 실행 파일 찾기"""
    # 가능한 위치들
    possible_paths = [
        r"C:\Program Files\FFmpeg\bin\ffmpeg.exe",
        r"C:\ProgramData\chocolatey\lib\ffmpeg\tools\ffmpeg\bin\ffmpeg.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.0.1-full_build\bin\ffmpeg.exe"),
    ]

    for path in possible_paths:
        if os.path.exists(path):
            return path

    # PATH에서 찾기
    try:
        result = subprocess.run(["where", "ffmpeg"], capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout.strip().split('\n')[0]
    except:
        pass

    return None

def convert_webm_to_mp3(webm_file, output_dir="music"):
    """webm을 mp3로 변환"""
    ffmpeg_path = find_ffmpeg()

    if not ffmpeg_path:
        print("ffmpeg를 찾을 수 없습니다. 터미널을 다시 시작해보세요.")
        return False

    # 출력 파일명 생성
    base_name = os.path.splitext(os.path.basename(webm_file))[0]
    output_file = os.path.join(output_dir, f"{base_name}.mp3")

    # 이미 존재하면 스킵
    if os.path.exists(output_file):
        print(f"이미 존재: {output_file}")
        return True

    # ffmpeg 명령어
    command = [
        ffmpeg_path,
        "-i", webm_file,
        "-vn",  # 비디오 제거
        "-ab", "192k",  # 비트레이트
        "-ar", "44100",  # 샘플레이트
        "-y",  # 덮어쓰기
        output_file
    ]

    try:
        print(f"변환 중: {webm_file} -> {output_file}")
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"완료: {output_file}")
            return True
        else:
            print(f"에러: {result.stderr}")
            return False
    except Exception as e:
        print(f"에러 발생: {e}")
        return False

if __name__ == "__main__":
    # music 폴더의 모든 webm 파일 찾기
    webm_files = glob.glob("music/*.webm")

    if not webm_files:
        print("webm 파일을 찾을 수 없습니다.")
    else:
        print(f"{len(webm_files)}개 webm 파일 발견")
        for webm_file in webm_files:
            convert_webm_to_mp3(webm_file)
        print("\n변환 완료!")
