// Jarvis_Intake.h
#pragma once

#include "CoreMinimal.h"
#include "Modules/ModuleManager.h"

// Global includes pro celý projekt
#include "GameFramework/Actor.h"
#include "GameFramework/Character.h"
#include "GameFramework/PlayerController.h"
#include "AIController.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"

class FJarvis_IntakeModule : public FDefaultGameModuleImpl
{
public:
	virtual void StartupModule() override
	{
		UE_LOG(LogTemp, Warning, TEXT("🔥 Jarvis Intake module STARTED!"));
	}

	virtual void ShutdownModule() override
	{
		UE_LOG(LogTemp, Warning, TEXT("🛑 Jarvis Intake module SHUTDOWN!"));
	}
};

IMPLEMENT_PRIMARY_GAME_MODULE(FJarvis_IntakeModule, Jarvis_Intake, "Jarvis_Intake");
