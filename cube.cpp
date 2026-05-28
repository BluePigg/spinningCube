#include <cstdio>
#include <math.h>
#include <string.h>
#include <unistd.h>
using namespace std;

int width = 100;
int height = 30;
int camDistance = 120;
int K1 = 60;

int cubeWidth = 10;

char buffer[100 * 30];
double zBuffer[100 * 30] = {
    0.,
};

double A = 0;
double B = 0;
double C = 0;

double A_cs[2] = {0., 0.};
double B_cs[2] = {0., 0.};
double C_cs[2] = {0., 0.};

double form1 = 0.;
double form2 = 0.;
double form3 = 0.;

double form4 = 0.;
double form5 = 0.;
double form6 = 0.;

double form7 = 0.;
double form8 = 0.;

double cacX(double i, double j, double k) {
  return i * form1 + j * form2 + k * form3;
}

double cacY(double i, double j, double k) {
  return i * form4 + j * form5 + k * form6;
}

double cacZ(double i, double j, double k) {
  return -i * sin(B) + j * form7 + k * form8;
}

void caculateForPoint(double i, double j, double k, char chr) {
  double x = cacX(i, j, k);
  double y = cacY(i, j, k);
  double z = cacZ(i, j, k) + camDistance;

  double ooz = 1 / z;
  int nx = (int)(width / 2. + x * ooz * K1 * 2);
  int ny = (int)(height / 2. + y * ooz * K1);

  int idx = nx + ny * width;
  if (idx > 0 && idx < width * height && zBuffer[idx] < ooz) {
    buffer[idx] = chr;
    zBuffer[idx] = ooz;
  }
}

int main() {
  while (1) {
    printf("\033[?25l\033[H");
    fflush(stdout);

    A_cs[0] = cos(A);
    A_cs[1] = sin(A);
    B_cs[0] = cos(B);
    B_cs[1] = sin(B);
    C_cs[0] = cos(C);
    C_cs[1] = sin(C);

    form1 = A_cs[0] * B_cs[0];
    form2 = A_cs[0] * B_cs[1] * C_cs[1] - A_cs[1] * C_cs[0];
    form3 = A_cs[0] * B_cs[1] * C_cs[0] + A_cs[1] * C_cs[1];

    form4 = A_cs[1] * B_cs[0];
    form5 = A_cs[1] * B_cs[1] * C_cs[1] + A_cs[0] * C_cs[0];
    form6 = A_cs[1] * B_cs[1] * C_cs[0] - A_cs[0] * C_cs[1];

    form7 = B_cs[0] * C_cs[1];
    form8 = B_cs[0] * C_cs[0];

    memset(buffer, ' ', width * height);
    for (int i = 0; i < sizeof(zBuffer) / sizeof(zBuffer[0]); i++)
      zBuffer[i] = 0.;
    for (double h = -cubeWidth; h < cubeWidth; h += 0.1) {
      for (double w = -cubeWidth; w < cubeWidth; w += 0.1) {
        caculateForPoint(h, w, cubeWidth, '#');
        caculateForPoint(w, cubeWidth, h, '$');
        caculateForPoint(cubeWidth, h, w, '%');
        caculateForPoint(h, w, -cubeWidth, '~');
        caculateForPoint(w, -cubeWidth, h, '+');
        caculateForPoint(-cubeWidth, h, w, ';');
      }
    }

    for (int k = 0; k < width * height; k++) {
      putchar(k % width ? buffer[k] : 10);
    }

    A += 0.05;
    B += 0.05;
    C += 0.01;
    usleep(1000 * 10);
  }
  return 0;
}
