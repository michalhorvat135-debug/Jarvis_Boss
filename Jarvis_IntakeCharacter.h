// Jarvis_IntakeCharacter.h
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "Particles/ParticleSystem.h"
#include "Sound/SoundCue.h"
#include "Jarvis_IntakeCharacter.generated.h"

UCLASS()
class JARVIS_INTAKE_API AJarvis_IntakeCharacter : public ACharacter
{
	GENERATED_BODY()

public:
	AJarvis_IntakeCharacter();

protected:
	virtual void BeginPlay() override;

	// Pohyb
	void MoveForward(float Value);
	void MoveRight(float Value);
	void StartJump();
	void StopJump();
	void StartSprint();
	void StopSprint();

	// Kamera
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
	class USpringArmComponent* CameraBoom;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
	class UCameraComponent* FollowCamera;

	// Sprint proměnné
	bool bIsSprinting;
	float WalkSpeed;
	float SprintSpeed;

	// Efekty narození
	UPROPERTY(EditAnywhere, Category="Spawn")
	UParticleSystem* SpawnEffect;

	UPROPERTY(EditAnywhere, Category="Spawn")
	USoundCue* SpawnSound;

public:
	virtual void Tick(float DeltaTime) override;
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

	// Logovací funkce (budoucí hook na GPT-5)
	UFUNCTION(BlueprintCallable, Category="Jarvis")
	void LogMessage(const FString& Message);
};
