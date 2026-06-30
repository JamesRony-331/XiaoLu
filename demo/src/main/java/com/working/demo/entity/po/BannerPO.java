package com.working.demo.entity.po;

import lombok.Data;

import java.time.LocalDateTime;

@Data
public class BannerPO {

    private Integer id;

    private String title;

    private String imageUrl;

    private String linkType;

    private String linkId;

    private Integer status;

    private Integer sort;

    private LocalDateTime createTime;

    private LocalDateTime updateTime;
}
