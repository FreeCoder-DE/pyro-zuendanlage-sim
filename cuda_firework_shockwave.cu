%%writefile cuda_firework_shockwave.cu
#include <iostream>
#include <vector>
#include <cmath>
#include <cuda_runtime.h>

// Echter CUDA-Kernel: Berechnet die Lichtintensitaet von 5 Millionen Funken parallel
__global__ void computeSparkIntensity(const float* distanzen, float* intensitaet, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        float d = distanzen[idx];
        // Lichtabnahme nach dem Abstandsgesetz: I = 1000 / (1 + d^2)
        intensitaet[idx] = 1000.0f / (1.0f + d * d);
    }
}

int main() {
    const int N = 5000000; // 5 Millionen Funken-Partikel
    size_t bytes = N * sizeof(float);

    std::vector<float> h_dist(N);
    std::vector<float> h_int(N);

    for (int i = 0; i < N; ++i) {
        h_dist[i] = (i % 100) * 0.5f; // Distanzen von 0.0m bis 49.5m
    }

    float *d_dist, *d_int;
    cudaMalloc(&d_dist, bytes);
    cudaMalloc(&d_int, bytes);

    cudaMemcpy(d_dist, h_dist.data(), bytes, cudaMemcpyHostToDevice);

    int threadsPerBlock = 256;
    int blocksPerGrid = (N + threadsPerBlock - 1) / threadsPerBlock;

    cudaEvent_t start, stop;
    cudaEventCreate(&start);
    cudaEventCreate(&stop);

    cudaEventRecord(start);
      computeSparkIntensity<<<blocksPerGrid, threadsPerBlock>>>(d_dist, d_int, N);
    cudaEventRecord(stop);

    cudaEventSynchronize(stop);
    float ms = 0;
    cudaEventElapsedTime(&ms, start, stop);

    cudaMemcpy(h_int.data(), d_int, bytes, cudaMemcpyDeviceToHost);

    std::cout << "=== NVIDIA CUDA SILVESTER SPARK SIMULATION ===" << std::endl;
    std::cout << "Berechnete Partikel : " << N << " Funken" << std::endl;
    std::cout << "GPU Rechenzeit      : " << ms << " ms" << std::endl;
    std::cout << "Intensitaet bei 0m  : " << h_int[0] << " Lux" << std::endl;
    std::cout << "Intensitaet bei 10m : " << h_int[20] << " Lux" << std::endl;

    cudaFree(d_dist);
    cudaFree(d_int);
    return 0;
}

%%bash
nvcc -O3 -arch=sm_75 cuda_firework_shockwave.cu -o cuda_firework
./cuda_firework
